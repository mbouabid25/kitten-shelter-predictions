from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FIGURES_DIR = DATA_DIR / "figures"
DIAGNOSTICS_DIR = DATA_DIR / "diagnostics"
MODELS_DIR = BASE_DIR / "models"

# External data endpoints
INTAKES_URL = "https://data.austintexas.gov/api/views/wter-evkm/rows.csv?accessType=DOWNLOAD"
OUTCOMES_URL = "https://data.austintexas.gov/api/views/9t4d-g238/rows.csv?accessType=DOWNLOAD"

# General settings
TIMEOUT = 120
RANDOM_SEED = 42
MAX_LOS_DAYS = 365
TEMPORAL_TEST_SIZE = 0.2
COX_PENALIZER = 0.1
PREDICTION_HORIZON_DAYS = 365
