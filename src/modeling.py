from __future__ import annotations

from typing import Iterable, List, Tuple

import pandas as pd
from lifelines import CoxPHFitter
from lifelines.utils import concordance_index
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from . import config
from .utils import existing_columns


def temporal_train_test_split(
    df: pd.DataFrame, time_col: str = "intake_dt", test_size: float = config.TEMPORAL_TEST_SIZE
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Split DataFrame chronologically by time_col."""
    ordered = df.sort_values(time_col)
    split_idx = int(len(ordered) * (1 - test_size))
    split_idx = max(split_idx, 1)
    train = ordered.iloc[:split_idx].copy()
    test = ordered.iloc[split_idx:].copy()
    return train, test


def get_feature_lists(df: pd.DataFrame) -> Tuple[List[str], List[str]]:
    categorical_candidates = [
        "intake_animal_type",
        "intake_sex_upon_intake",
        "intake_breed",
        "intake_color",
        "intake_season",
    ]
    numeric_candidates = [
        "intake_month",
        "weekend_intake",
        "is_black_color",
        "name_length",
        "has_name",
        "is_senior",
        "kitten_season",
    ]
    cat_cols = existing_columns(df, categorical_candidates)
    num_cols = existing_columns(df, numeric_candidates)
    return cat_cols, num_cols


def build_preprocessor(categorical_cols: Iterable[str], numeric_cols: Iterable[str]) -> ColumnTransformer:
    # OneHotEncoder changed the `sparse` keyword to `sparse_output` in newer sklearn versions.
    # Try the new parameter first and fall back for older versions for compatibility.
    try:
        categorical_transformer = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    except TypeError:
        categorical_transformer = OneHotEncoder(handle_unknown="ignore", sparse=False)
    numeric_transformer = Pipeline(steps=[("scaler", StandardScaler())])

    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", categorical_transformer, list(categorical_cols)),
            ("numeric", numeric_transformer, list(numeric_cols)),
        ],
        remainder="drop",
    )
    return preprocessor


def transform_features(
    preprocessor: ColumnTransformer, X: pd.DataFrame
) -> Tuple[pd.DataFrame, List[str]]:
    """Transform features and return DataFrame with feature names."""
    transformed = preprocessor.transform(X)
    feature_names = list(preprocessor.get_feature_names_out())
    transformed_df = pd.DataFrame(transformed, columns=feature_names, index=X.index)
    return transformed_df, feature_names


def fit_cox_model(
    df_features: pd.DataFrame,
    durations: pd.Series,
    events: pd.Series,
    penalizer: float = config.COX_PENALIZER,
) -> CoxPHFitter:
    """Fit Cox proportional hazards model and return the fitted instance."""
    design_matrix = df_features.copy()
    design_matrix["los_days"] = durations
    design_matrix["event_adopted"] = events
    cox = CoxPHFitter(penalizer=penalizer)
    cox.fit(design_matrix, duration_col="los_days", event_col="event_adopted")
    return cox


def evaluate_concordance(
    cox: CoxPHFitter,
    features_df: pd.DataFrame,
    durations: pd.Series,
    events: pd.Series,
) -> float:
    """Calculate concordance index for given dataset."""
    partial_hazards = cox.predict_partial_hazard(features_df)
    return concordance_index(durations, partial_hazards, events)
