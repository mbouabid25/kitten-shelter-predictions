import pandas as pd
from lifelines import CoxPHFitter
from lifelines.statistics import proportional_hazard_test


def proportional_hazards_summary(
    cox: CoxPHFitter, design_matrix: pd.DataFrame, alpha: float = 0.05
) -> pd.DataFrame:
    """Run PH test and return summary DataFrame."""
    ph_test = proportional_hazard_test(cox, design_matrix, time_transform="rank")
    summary = ph_test.summary.reset_index().rename(columns={"index": "covariate"})
    summary["violation"] = summary["p"].astype(float) < alpha
    return summary


def schoenfeld_summary(cox: CoxPHFitter, design_matrix: pd.DataFrame) -> pd.DataFrame:
    """Compute basic statistics over Schoenfeld residuals."""
    residuals = cox.compute_residuals(design_matrix, "schoenfeld")
    return residuals.describe().T
