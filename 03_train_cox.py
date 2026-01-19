import json
import logging
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from lifelines import __version__ as lifelines_version
from sklearn import __version__ as sklearn_version

from src import config
from src.modeling import (
    build_preprocessor,
    evaluate_concordance,
    fit_cox_model,
    get_feature_lists,
    temporal_train_test_split,
    transform_features,
)
from src.utils import ensure_dir, set_seed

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
    set_seed(config.RANDOM_SEED)
    ensure_dir(config.MODELS_DIR)
    ensure_dir(config.DATA_DIR)

    df = load_dataset()
    train_df, test_df = temporal_train_test_split(df, time_col="intake_dt")

    categorical_cols, numeric_cols = get_feature_lists(train_df)
    preprocessor = build_preprocessor(categorical_cols, numeric_cols)

    X_train = train_df[categorical_cols + numeric_cols]
    X_test = test_df[categorical_cols + numeric_cols]
    y_train = train_df["event_adopted"]
    durations_train = train_df["los_days"]
    durations_test = test_df["los_days"]

    preprocessor.fit(X_train)
    train_features_df, feature_names = transform_features(preprocessor, X_train)
    test_features_df, _ = transform_features(preprocessor, X_test)

    cox = fit_cox_model(train_features_df, durations_train, y_train)

    c_index_train = evaluate_concordance(cox, train_features_df, durations_train, y_train)
    c_index_test = evaluate_concordance(cox, test_features_df, durations_test, test_df["event_adopted"])

    joblib.dump(preprocessor, Path(config.MODELS_DIR) / "preprocessor.pkl")
    joblib.dump(cox, Path(config.MODELS_DIR) / "cox_model.pkl")

    metadata = {
        "feature_names": feature_names,
        "categorical_features": categorical_cols,
        "numeric_features": numeric_cols,
        "strata": None,
        "train_period": [
            train_df["intake_dt"].min().isoformat(),
            train_df["intake_dt"].max().isoformat(),
        ],
        "test_period": [
            test_df["intake_dt"].min().isoformat(),
            test_df["intake_dt"].max().isoformat(),
        ],
        "n_train": len(train_df),
        "n_test": len(test_df),
        "penalizer": config.COX_PENALIZER,
        "date_trained": datetime.utcnow().isoformat(),
        "library_versions": {
            "pandas": pd.__version__,
            "sklearn": sklearn_version,
            "lifelines": lifelines_version,
        },
    }

    metrics = {
        "c_index_train": c_index_train,
        "c_index_test": c_index_test,
        "n_train": len(train_df),
        "n_test": len(test_df),
    }

    metadata_path = Path(config.MODELS_DIR) / "model_metadata.json"
    metrics_path = Path(config.DATA_DIR) / "train_eval_metrics.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    logging.info("Saved model artifacts to %s", config.MODELS_DIR)
    logging.info("Train/Test concordance: %.3f / %.3f", c_index_train, c_index_test)


if __name__ == "__main__":
    main()
