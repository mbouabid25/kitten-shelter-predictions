import pandas as pd

from .utils import parse_age_to_years


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add derived columns required for survival modeling."""
    data = df.copy()

    if "intake_dt" in data.columns:
        data["intake_month"] = data["intake_dt"].dt.month
        data["weekend_intake"] = data["intake_dt"].dt.weekday.isin([5, 6]).astype(int)
        data["intake_season"] = data["intake_dt"].dt.month.map(_month_to_season)
        data["kitten_season"] = data["intake_dt"].dt.month.isin([5, 6, 7, 8, 9]).astype(int)

    color_series = data.get("intake_color", pd.Series(dtype=str))
    data["is_black_color"] = color_series.fillna("").str.contains("black", case=False).astype(int)

    name_series = data.get("intake_name", pd.Series(dtype=str))
    stripped = name_series.fillna("").str.strip()
    data["name_length"] = stripped.str.len()
    data["has_name"] = (stripped != "").astype(int)

    age_series = data.get("intake_age_upon_intake", pd.Series(dtype=str))
    data["is_senior"] = age_series.apply(parse_age_to_years).apply(
        lambda years: int(years is not None and years >= 7)
    )

    return data


def _month_to_season(month: int | float | None) -> str:
    if pd.isna(month):
        return "unknown"
    month = int(month)
    if month in (12, 1, 2):
        return "winter"
    if month in (3, 4, 5):
        return "spring"
    if month in (6, 7, 8):
        return "summer"
    return "fall"
