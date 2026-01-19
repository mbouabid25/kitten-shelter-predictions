import itertools
import logging
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import plotly.graph_objects as go
from lifelines import KaplanMeierFitter
from lifelines.statistics import logrank_test

from src import config
from src.utils import ensure_dir

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s:%(message)s")


STRATA_VARS = ["intake_animal_type", "is_black_color", "is_senior", "has_name"]


def load_dataset() -> pd.DataFrame:
    data_path = Path(config.DATA_DIR) / "austin_shelter_data_clean.csv"
    df = pd.read_csv(data_path)
    df["los_days"] = pd.to_numeric(df["los_days"], errors="coerce")
    df["event_adopted"] = df["event_adopted"].fillna(0).astype(int)
    df["intake_dt"] = pd.to_datetime(df["intake_dt"], errors="coerce")
    df["outcome_dt"] = pd.to_datetime(df["outcome_dt"], errors="coerce")
    df = df.dropna(subset=["los_days", "intake_dt", "outcome_dt"])
    return df


def plot_km_curves(df: pd.DataFrame, group_col: str, output_dir: Path) -> None:
    kmf = KaplanMeierFitter()
    plt.figure(figsize=(8, 6))
    grouped = df.groupby(group_col)
    traces = []
    for label, group in grouped:
        if group.empty:
            continue
        kmf.fit(group["los_days"], event_observed=group["event_adopted"], label=str(label))
        kmf.plot_survival_function()
        survival_df = kmf.survival_function_.reset_index().rename(columns={"timeline": "time"})
        traces.append(go.Scatter(x=survival_df["time"], y=survival_df[kmf._label], mode="lines", name=str(label)))

    plt.title(f"Kaplan-Meier Survival by {group_col}")
    plt.xlabel("Days from intake")
    plt.ylabel("Survival probability")
    plt.xlim(0, config.MAX_LOS_DAYS)
    plt.grid(alpha=0.3)

    png_path = output_dir / f"km_{group_col}.png"
    plt.savefig(png_path, bbox_inches="tight")
    plt.close()
    logging.info("Saved KM plot for %s to %s", group_col, png_path)

    if traces:
        fig = go.Figure(traces)
        fig.update_layout(
            title=f"KM Survival by {group_col}",
            xaxis_title="Days from intake",
            yaxis_title="Survival probability",
            template="plotly_white",
        )
        html_path = output_dir / f"km_{group_col}.html"
        fig.write_html(str(html_path))
        logging.info("Saved interactive KM plot for %s to %s", group_col, html_path)


def run_logrank_tests(df: pd.DataFrame, group_col: str) -> list[dict]:
    results = []
    groups = df[group_col].fillna("Unknown").unique()
    for a, b in itertools.combinations(groups, 2):
        group_a = df[df[group_col] == a]
        group_b = df[df[group_col] == b]
        if group_a.empty or group_b.empty:
            continue
        test = logrank_test(
            group_a["los_days"],
            group_b["los_days"],
            event_observed_A=group_a["event_adopted"],
            event_observed_B=group_b["event_adopted"],
        )
        results.append(
            {
                "group_variable": group_col,
                "group_a": a,
                "group_b": b,
                "p_value": test.p_value,
                "test_statistic": test.test_statistic,
                "n_a": len(group_a),
                "n_b": len(group_b),
            }
        )
    return results


def main() -> None:
    ensure_dir(config.FIGURES_DIR)
    df = load_dataset()
    all_results: list[dict] = []

    for var in STRATA_VARS:
        if var not in df.columns:
            logging.warning("Skipping %s because column not found", var)
            continue
        plot_km_curves(df, var, Path(config.FIGURES_DIR))
        all_results.extend(run_logrank_tests(df, var))

    results_path = Path(config.DATA_DIR) / "logrank_results.csv"
    pd.DataFrame(all_results).to_csv(results_path, index=False)
    logging.info("Saved log-rank test results to %s", results_path)


if __name__ == "__main__":
    main()
