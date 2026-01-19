import io
import logging
import random
import re
from pathlib import Path
from typing import Iterable, List, Optional

import numpy as np
import pandas as pd
import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s",
)


def ensure_dir(path: Path | str) -> None:
    """Create directory if it does not exist."""
    Path(path).mkdir(parents=True, exist_ok=True)


def to_snake_case(name: str) -> str:
    """Convert strings like 'Intake DateTime' to 'intake_datetime'."""
    name = re.sub(r"[^\w\s]", " ", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    name = "_".join(name.split())
    return name.lower()


def parse_age_to_years(age_str: str | float | None) -> Optional[float]:
    """Parse age strings such as '2 years', '6 months', or '10 weeks'."""
    if age_str is None or (isinstance(age_str, float) and np.isnan(age_str)):
        return None
    if isinstance(age_str, (int, float)):
        return float(age_str)

    text = str(age_str).strip().lower()
    if not text:
        return None

    match = re.match(r"([0-9]*\.?[0-9]+)\s*([a-z]+)", text)
    if not match:
        return None

    value = float(match.group(1))
    unit = match.group(2)

    if unit.startswith("year"):
        return value
    if unit.startswith("month"):
        return value / 12
    if unit.startswith("week"):
        return value / 52
    if unit.startswith("day"):
        return value / 365
    return None


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)


def download_csv(url: str, timeout: int) -> pd.DataFrame:
    """Download CSV content from URL into a DataFrame."""
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return pd.read_csv(io.BytesIO(response.content))


def existing_columns(df: pd.DataFrame, candidates: Iterable[str]) -> List[str]:
    """Return columns from candidates that are present in df."""
    return [col for col in candidates if col in df.columns]
