import io
import contextlib
import json
import logging
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from lifelines import CoxPHFitter

from src import config
from src.diagnostics import proportional_hazards_summary, schoenfeld_summary
from src.modeling import (
    evaluate_concordance,
    get_feature_lists,
    temporal_train_test_split,
    transform_features,
)
from src.utils import ensure_dir

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s:%(message)s")


def load_dataset() -> pd.DataFrame:
    data_path = Path(config.DATA_DIR) / "austin_shelter_data_clean.csv"
    df = pd.read_csv(data_path)
    df["intake_dt"] = pd.to_datetime(df["intake_dt"], errors="coerce")
    df["los_days"] = pd.to_numeric(df["los_days"], errors="coerce")
    df["event_adopted"] = df["event_adopted"].fillna(0).astype(int)
    df = df.dropna(subset=["intake_dt", "los_days"])
    return df


def main() -> None:
    ensure_dir(config.DIAGNOSTICS_DIR)
    df = load_dataset()

    preprocessor = joblib.load(Path(config.MODELS_DIR) / "preprocessor.pkl")
    cox: CoxPHFitter = joblib.load(Path(config.MODELS_DIR) / "cox_model.pkl")
    metadata_path = Path(config.MODELS_DIR) / "model_metadata.json"
    metadata = {}
    if metadata_path.exists():
        with open(metadata_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)

    train_df, test_df = temporal_train_test_split(df, time_col="intake_dt")
    categorical_cols = metadata.get("categorical_features") or get_feature_lists(train_df)[0]
    numeric_cols = metadata.get("numeric_features") or get_feature_lists(train_df)[1]

    X_train = train_df[categorical_cols + numeric_cols]
    X_test = test_df[categorical_cols + numeric_cols]

    train_features_df, _ = transform_features(preprocessor, X_train)
    test_features_df, _ = transform_features(preprocessor, X_test)

    design_matrix = train_features_df.copy()
    design_matrix["los_days"] = train_df["los_days"].values
    design_matrix["event_adopted"] = train_df["event_adopted"].values

    ph_results = proportional_hazards_summary(cox, design_matrix)
    violations = ph_results[ph_results["violation"]]["covariate"].tolist()

    schoenfeld_stats = schoenfeld_summary(cox, design_matrix)
    schoenfeld_path = Path(config.DIAGNOSTICS_DIR) / "schoenfeld_summary.csv"
    schoenfeld_stats.to_csv(schoenfeld_path)
    logging.info("Saved Schoenfeld residual summary to %s", schoenfeld_path)

    buffer = io.StringIO()
    # Some lifelines versions do not accept a `file=` kwarg; capture printed output instead.
    with contextlib.redirect_stdout(buffer):
        cox.check_assumptions(design_matrix, show_plots=False, p_value_threshold=0.05)
    assumption_text = buffer.getvalue()

    base_cindex_train = evaluate_concordance(cox, train_features_df, train_df["los_days"], train_df["event_adopted"])
    base_cindex_test = evaluate_concordance(cox, test_features_df, test_df["los_days"], test_df["event_adopted"])

    mitigation_applied = False
    refit_cindex_train = None
    refit_cindex_test = None

    if violations:
        strata_col = "intake_animal_type" if "intake_animal_type" in train_df.columns else None
        if strata_col:
            logging.info("Refitting stratified Cox model due to PH violations")
            train_features_strata = train_features_df.copy()
            test_features_strata = test_features_df.copy()
            train_features_strata[strata_col] = train_df[strata_col].fillna("Unknown").values
            test_features_strata[strata_col] = test_df[strata_col].fillna("Unknown").values

            design_refit = train_features_strata.copy()
            design_refit["los_days"] = train_df["los_days"].values
            design_refit["event_adopted"] = train_df["event_adopted"].values

            stratified_cox = CoxPHFitter(penalizer=config.COX_PENALIZER)
            stratified_cox.fit(
                design_refit,
                duration_col="los_days",
                event_col="event_adopted",
                strata=[strata_col],
            )

            refit_cindex_train = evaluate_concordance(
                stratified_cox, train_features_strata, train_df["los_days"], train_df["event_adopted"]
            )
            refit_cindex_test = evaluate_concordance(
                stratified_cox, test_features_strata, test_df["los_days"], test_df["event_adopted"]
            )
            joblib.dump(stratified_cox, Path(config.MODELS_DIR) / "cox_model_refit.pkl")
            mitigation_applied = True
            metadata["strata"] = strata_col
            metadata["refit_concordance"] = {
                "train": refit_cindex_train,
                "test": refit_cindex_test,
            }
        else:
            logging.warning("PH violations detected but no strata column available; skipping refit")

    report_lines = [
        f"# Proportional Hazards Diagnostics ({datetime.utcnow().date().isoformat()})",
        "",
        "## Detected Violations",
        f"- Violating covariates: {violations if violations else 'None'}",
        "",
        "## Base Model Metrics",
        f"- Concordance (train/test): {base_cindex_train:.3f} / {base_cindex_test:.3f}",
        "",
        "## Mitigation",
    ]
    if mitigation_applied:
        report_lines.extend(
            [
                f"- Applied stratification on `{strata_col}` due to PH violations.",
                f"- Stratified concordance (train/test): {refit_cindex_train:.3f} / {refit_cindex_test:.3f}",
                "- Saved refit model to models/cox_model_refit.pkl",
            ]
        )
    else:
        report_lines.append("- No mitigation applied.")

    report_lines.extend(
        [
            "",
            "## Lifelines Check Assumptions Output",
            "",
            "```\n" + assumption_text + "\n```",
        ]
    )

    report_path = Path(config.DIAGNOSTICS_DIR) / "assumption_report.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))
    logging.info("Wrote assumption report to %s", report_path)

    if metadata_path.exists():
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)
        logging.info("Updated model metadata with diagnostics info")


if __name__ == "__main__":
    main()
