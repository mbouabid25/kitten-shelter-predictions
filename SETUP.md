# Setup & Run Guide

## Prerequisites

- Python 3.10+
- pip or conda
- Git

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/mbouabid25/kitten-shelter-predictions.git
cd kitten-shelter-predictions
```

### 2. Create a Virtual Environment
```bash
# Using venv
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Or using conda
conda create -n kitten-predict python=3.10
conda activate kitten-predict
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Key packages:**
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - ML preprocessing & feature engineering
- `lifelines` - Survival analysis (Cox proportional hazards)
- `streamlit` - Interactive web app
- `plotly` - Interactive visualizations
- `pillow` - Image processing
- `torch` & `torchvision` - Deep learning (breed & age prediction)
- `opencv-python` - Computer vision

## Project Structure

```
├── 01_data_prep.py           # Data cleaning & merging
├── 02_eda_survival.py        # Kaplan-Meier plots & log-rank tests
├── 03_train_cox.py           # Train Cox proportional hazards model
├── 04_diagnostics.py         # Model diagnostics (Schoenfeld residuals)
├── 05_app_streamlit.py       # Interactive Streamlit web app
├── src/
│   ├── config.py             # Configuration & paths
│   ├── features.py           # Feature engineering
│   ├── modeling.py           # Model training utilities
│   ├── vision.py             # Image analysis (breed, color, age)
│   ├── diagnostics.py        # Survival analysis diagnostics
│   └── utils.py              # Helper utilities
├── data/
│   ├── austin_shelter_data_clean.csv  # Cleaned dataset
│   ├── diagnostics/          # Diagnostic outputs
│   └── figures/              # EDA visualizations
├── models/
│   ├── preprocessor.pkl      # Fitted scikit-learn preprocessor
│   ├── cox_model.pkl         # Trained Cox model
│   └── model_metadata.json   # Model configuration & feature names
├── requirements.txt          # Python dependencies
└── README.md                 # Project overview
```

## Running the Pipeline

### Option A: Run Full Pipeline (All Steps)
```bash
# Step 1: Prepare data
python 01_data_prep.py

# Step 2: Exploratory analysis
python 02_eda_survival.py

# Step 3: Train Cox model
python 03_train_cox.py

# Step 4: Diagnostics
python 04_diagnostics.py
```

### Option B: Run the Streamlit App (Recommended)
The app uses pre-trained models, so you can skip the pipeline and go straight to the UI:

```bash
streamlit run 05_app_streamlit.py
```

**The app will open at:** `http://localhost:8501`

#### App Features:
- **Upload an animal photo** → AI extracts breed, color, age predictions
- **Manual intake form** → Specify animal type, breed, color, intake date
- **Survival prediction** → Cox model predicts length of stay (LOS)
- **Hazard ratios** → View breed-specific risk factors

## Testing

Run the test suite to verify everything is working:

```bash
pytest -q              # Quick test summary
pytest -v              # Verbose output
pytest --cov          # With coverage report
```

**Test files:**
- `tests/test_02_eda_smoke.py` - EDA script validation
- `tests/test_03_train_smoke.py` - Model training validation
- `tests/test_04_diagnostics_smoke.py` - Diagnostics validation
- `tests/test_app_predict.py` - App prediction logic
- `tests/test_app_breed_filter.py` - Breed dropdown filtering
- `tests/test_app_color_options.py` - Color dropdown options
- `tests/test_hazard_table_robust.py` - Hazard ratio table parsing
- `tests/test_app_strata_handling.py` - Stratification handling

## Model Artifacts

Pre-trained models are included:
- **preprocessor.pkl** - Scikit-learn ColumnTransformer for feature scaling/encoding
- **cox_model.pkl** (or cox_model_refit.pkl) - Fitted CoxPHFitter from lifelines
- **model_metadata.json** - Feature names, categories, model configuration

These are loaded automatically by the Streamlit app.

## Troubleshooting

### Import errors or missing packages?
```bash
pip install -r requirements.txt --upgrade
```

### Streamlit not found?
```bash
python -m streamlit run 05_app_streamlit.py
```

### Port 8501 already in use?
```bash
streamlit run 05_app_streamlit.py --server.port 8502
```

### Model artifacts missing?
The repo includes pre-trained models. If you want to retrain:
```bash
python 01_data_prep.py
python 03_train_cox.py
```

## Dataset

**Source:** Austin Animal Center shelter data (2013-2022)  
**Target:** Time-to-home (length of stay in days)  
**Features:** Animal type, breed, color, intake date, age, etc.

The cleaned dataset (`data/austin_shelter_data_clean.csv`) includes:
- 130,000+ animal records
- Survival outcomes (adopted, transferred, died, etc.)
- Feature columns for model training

## Key Dependencies Versions

```
pandas >= 1.5.0
numpy >= 1.23.0
scikit-learn >= 1.2.0
lifelines >= 0.27.0
streamlit >= 1.20.0
plotly >= 5.0.0
torch >= 2.0.0
torchvision >= 0.15.0
pillow >= 9.0.0
opencv-python >= 4.6.0
```

## Performance Notes

- **Data prep:** ~10-30 seconds (merging 130k+ records)
- **Model training:** ~1-2 minutes
- **EDA plots:** ~30 seconds
- **Streamlit app:** Real-time (~100ms per prediction)

## Contact & Attribution

Built for the Austin Animal Center dataset.  
For questions or issues, open a GitHub issue in the repository.
