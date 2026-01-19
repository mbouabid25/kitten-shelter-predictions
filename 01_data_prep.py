import logging
from pathlib import Path

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype, is_numeric_dtype

from src import config
from src.features import engineer_features
from src.utils import download_csv, ensure_dir, to_snake_case, existing_columns

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s",
)


def _normalize_columns(df: pd.DataFrame, prefix: str) -> pd.DataFrame:
    renamed = {col: f"{prefix}_{to_snake_case(col)}" for col in df.columns}
    return df.rename(columns=renamed)


def main() -> None:
    ensure_dir(config.DATA_DIR)

    logging.info("Downloading intake data from %s", config.INTAKES_URL)
    intakes_raw = download_csv(config.INTAKES_URL, timeout=config.TIMEOUT)

    logging.info("Downloading outcome data from %s", config.OUTCOMES_URL)
    outcomes_raw = download_csv(config.OUTCOMES_URL, timeout=config.TIMEOUT)

    intakes = _normalize_columns(intakes_raw, "intake")
    outcomes = _normalize_columns(outcomes_raw, "outcome")

    # Parse datetimes and coerce to timezone-naive datetime64[ns].
    # merge_asof requires the 'on' keys to be numeric or datetime dtype and the same on both sides.
    # Find the actual normalized datetime columns (different snake-case variants may exist)
    intake_dt_col_candidates = ["intake_datetime", "intake_date_time", "intake_date_time"]
    outcome_dt_col_candidates = ["outcome_datetime", "outcome_date_time", "outcome_date_time"]

    intake_dt_col = existing_columns(intakes, intake_dt_col_candidates)
    outcome_dt_col = existing_columns(outcomes, outcome_dt_col_candidates)

    if not intake_dt_col:
        raise KeyError(
            f"Could not find an intake datetime column in intakes; available columns: {list(intakes.columns)}"
        )
    if not outcome_dt_col:
        raise KeyError(
            f"Could not find an outcome datetime column in outcomes; available columns: {list(outcomes.columns)}"
        )

    intake_dt_col = intake_dt_col[0]
    outcome_dt_col = outcome_dt_col[0]

    intakes["intake_dt"] = pd.to_datetime(intakes.get(intake_dt_col), errors="coerce", utc=True)
    outcomes["outcome_dt"] = pd.to_datetime(outcomes.get(outcome_dt_col), errors="coerce", utc=True)

    # If tz-aware, convert to timezone-naive (UTC then drop tz info).
    # Only use .dt accessor if the series is datetimelike
    if is_datetime64_any_dtype(intakes["intake_dt"]) and getattr(intakes["intake_dt"].dt, "tz", None) is not None:
        intakes["intake_dt"] = intakes["intake_dt"].dt.tz_convert(None)
    if is_datetime64_any_dtype(outcomes["outcome_dt"]) and getattr(outcomes["outcome_dt"].dt, "tz", None) is not None:
        outcomes["outcome_dt"] = outcomes["outcome_dt"].dt.tz_convert(None)

    # Ensure the merge keys are the correct dtype for merge_asof
    if not (
        (is_datetime64_any_dtype(intakes["intake_dt"]) and is_datetime64_any_dtype(outcomes["outcome_dt"]))
        or (is_numeric_dtype(intakes["intake_dt"]) and is_numeric_dtype(outcomes["outcome_dt"]))
    ):
        raise ValueError(
            "merge_asof requires 'left_on' and 'right_on' to be both numeric or datetime dtypes. "
            "Check parsing of 'intake_datetime' and 'outcome_datetime'."
        )

    intakes = intakes.dropna(subset=["intake_animal_id", "intake_dt"])
    outcomes = outcomes.dropna(subset=["outcome_animal_id", "outcome_dt"])

    intakes = intakes.sort_values("intake_dt")
    outcomes = outcomes.sort_values("outcome_dt")

    logging.info("Matching intakes to first subsequent outcomes using merge_asof")
    logging.info(
        "intake_dt dtype: %s, outcome_dt dtype: %s",
        intakes["intake_dt"].dtype,
        outcomes["outcome_dt"].dtype,
    )
    merged = pd.merge_asof(
        intakes,
        outcomes,
        left_on="intake_dt",
        right_on="outcome_dt",
        left_by="intake_animal_id",
        right_by="outcome_animal_id",
        direction="forward",
        suffixes=("", "_outcome"),
    )

    merged = merged.dropna(subset=["outcome_dt"])

    merged["los_days"] = (
        merged["outcome_dt"] - merged["intake_dt"]
    ).dt.total_seconds() / 86400
    merged = merged[(merged["los_days"] >= 0) & (merged["los_days"] <= config.MAX_LOS_DAYS)]

    outcome_type = merged.get("outcome_outcome_type", pd.Series(dtype=str)).fillna("")
    merged["event_adopted"] = outcome_type.str.lower().eq("adoption").astype(int)

    merged = engineer_features(merged)

    output_path = Path(config.DATA_DIR) / "austin_shelter_data_clean.csv"
    merged.to_csv(output_path, index=False)
    logging.info("Saved cleaned dataset to %s (%d rows)", output_path, len(merged))


if __name__ == "__main__":
    main()
