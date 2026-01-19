# Time-to-Home — AAC Survival Analysis

End-to-end survival modeling workflow for Austin Animal Center intake-to-adoption times. The pipeline downloads fresh data from the City of Austin Socrata API, cleans and engineers features, trains a Cox proportional hazards model, runs diagnostics, and exposes an interactive Streamlit app.

[![CI](https://github.com/mbouabid25/candidate-fit-predictor/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mbouabid25/candidate-fit-predictor/actions/workflows/ci.yml)

## Setup
1. Python 3.10+
2. Install dependencies: `pip install -r requirements.txt`

## Tests & Continuous Integration ✅

Run the project's smoke tests locally:

1. Install dev/test dependencies (if you haven't already):

```bash
pip install -r requirements.txt
```

2. Execute the test suite:

```bash
python -m pytest -q
```

CI (GitHub Actions) is configured to run the above test command on push and pull requests to the repository; see `.github/workflows/ci.yml` for details.

The CI workflow runs tests across supported Python versions (3.10–3.12) and also runs `flake8` linting before tests.

## Run order
1. `python 01_data_prep.py` — fetch intake/outcome data, match intake→outcome, build `data/austin_shelter_data_clean.csv`.
2. `python 02_eda_survival.py` — Kaplan-Meier curves + log-rank tests saved under `data/figures/` and `data/logrank_results.csv`.
3. `python 03_train_cox.py` — temporal split, train Cox PH, save `models/preprocessor.pkl`, `models/cox_model.pkl`, `models/model_metadata.json`, and `data/train_eval_metrics.json`.
4. `python 04_diagnostics.py` — proportional hazards diagnostics, Schoenfeld summaries under `data/diagnostics/`, optional stratified refit `models/cox_model_refit.pkl`.
5. `streamlit run 05_app_streamlit.py` — interactive survival estimates, expected LOS, and hazard ratios.

## Notes
- Data pulled live from Socrata endpoints (intakes/outcomes); no manual CSVs required.
- Random seed fixed to 42; max modeled LOS capped at 365 days.
- Model inputs use only intake-time features to avoid leakage.

## Image-based feature extraction (optional)
- The Streamlit app can auto-suggest breed, color, and age class from an uploaded animal photo.
- Dependencies: `torch`, `torchvision`, `pillow`, `opencv-python` are included in `requirements.txt`.
- Breed: ImageNet-pretrained ResNet50 top-1 label (dog/cat breeds) feeds `intake_breed` and `intake_animal_type`.
- Color: OpenCV k-means over pixels → dominant color + black percentage → `intake_color`, `is_black_color` (auto-crops the detected animal to avoid background bias).
- Age: Binary "baby vs adult" classifier scaffold using ResNet18; if you fine-tune on AAC images, save weights to `models/age_classifier.pth` and the app will pick them up. Without weights, it defaults to “adult” to avoid random guesses.
