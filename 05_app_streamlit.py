import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from PIL import Image

from src import config
from src.vision import (
    AgeEstimator,
    dominant_color_info,
    infer_animal_type_from_label,
    load_breed_model,
    predict_breed,
    load_detection_model,
    detect_animal_crop,
    grabcut_mask,
    fallback_intensity_mask,
)


@st.cache_resource(show_spinner=False)
def get_breed_model():
    try:
        return load_breed_model()
    except Exception:
        return None


@st.cache_resource(show_spinner=False)
def get_age_estimator():
    try:
        weights_path = Path(config.MODELS_DIR) / "age_classifier.pth"
        return AgeEstimator(weights_path=weights_path)
    except Exception:
        return None


@st.cache_resource(show_spinner=False)
def get_detector_model():
    try:
        return load_detection_model()
    except Exception:
        return None


def load_artifacts():
    preprocessor = joblib.load(Path(config.MODELS_DIR) / "preprocessor.pkl")
    model_path = Path(config.MODELS_DIR) / "cox_model_refit.pkl"
    if not model_path.exists():
        model_path = Path(config.MODELS_DIR) / "cox_model.pkl"
    cox = joblib.load(model_path)
    with open(Path(config.MODELS_DIR) / "model_metadata.json", "r", encoding="utf-8") as f:
        metadata = json.load(f)
    return preprocessor, cox, metadata, model_path.name


def month_to_season(month: int) -> str:
    if month in (12, 1, 2):
        return "winter"
    if month in (3, 4, 5):
        return "spring"
    if month in (6, 7, 8):
        return "summer"
    return "fall"


def extract_features_from_image(image: Image.Image) -> dict:
    """Run breed/color/age inference on an uploaded image."""
    suggestions: dict = {}

    detector = get_detector_model()
    cropped_image, bbox, cropped = detect_animal_crop(image, detector) if detector else (image, None, False)
    fg_mask = None
    if bbox is not None:
        # Run grabcut on the cropped image with a slight inset rectangle to reduce background bleed.
        w, h = cropped_image.size
        inset = max(int(0.05 * min(w, h)), 1)
        width = max(w - 2 * inset, 2)
        height = max(h - 2 * inset, 2)
        rect = (inset, inset, width, height)
        fg_mask = grabcut_mask(cropped_image, rect)
    else:
        # fallback: center mask on the original image to avoid background dominance
        w, h = image.size
        inset = max(int(0.15 * min(w, h)), 1)
        width = max(w - 2 * inset, 2)
        height = max(h - 2 * inset, 2)
        rect = (inset, inset, width, height)
        fg_mask = grabcut_mask(image, rect)
        if fg_mask is not None:
            cropped_image = image

    if fg_mask is None or fg_mask.sum() < 50:
        fg_mask = fallback_intensity_mask(cropped_image if cropped else image)
        if fg_mask is not None and not cropped:
            cropped_image = image
    if cropped:
        suggestions["crop_bbox"] = bbox
        suggestions["crop_applied"] = True
    else:
        suggestions["crop_applied"] = False

    color_info = dominant_color_info(cropped_image, mask=fg_mask)
    suggestions["intake_color"] = color_info["dominant_color_name"]
    suggestions["is_black_color"] = int(color_info["is_black"])
    suggestions["color_black_fraction"] = color_info["black_fraction"]

    breed_bundle = get_breed_model()
    if breed_bundle:
        preds = predict_breed(cropped_image, breed_bundle, topk=3)
        if preds:
            top_label, top_prob = preds[0]
            suggestions["intake_breed"] = top_label
            suggestions["intake_animal_type"] = infer_animal_type_from_label(top_label)
            suggestions["breed_topk"] = preds

    age_estimator = get_age_estimator()
    if age_estimator:
        age_label, confidence, trained = age_estimator.predict(cropped_image)
        suggestions["age_label"] = age_label
        suggestions["age_confidence"] = confidence
        suggestions["age_trained"] = trained
        suggestions["age_years"] = 0.5 if age_label == "baby" else 5.0
        suggestions["is_senior"] = int(suggestions["age_years"] >= 7)

    return suggestions


def render_image_suggestions(suggestions: dict) -> None:
    parts = []
    if suggestions.get("crop_applied"):
        parts.append("Image cropped to detected animal for color/breed/age.")
    if "intake_breed" in suggestions:
        breed_text = suggestions["intake_breed"]
        if "breed_topk" in suggestions:
            topk = ", ".join(f"{lbl} ({prob*100:.1f}%)" for lbl, prob in suggestions["breed_topk"])
            breed_text = f"{breed_text} (top picks: {topk})"
        parts.append(f"Breed: {breed_text}")
    if "intake_color" in suggestions:
        frac = suggestions.get("color_black_fraction")
        blk = f" (black px {frac:.0%})" if frac is not None else ""
        parts.append(f"Color: {suggestions['intake_color']}{blk}")
    if "age_label" in suggestions:
        conf = suggestions.get("age_confidence")
        trained = suggestions.get("age_trained", False)
        suffix = f" ({conf*100:.0f}% confidence)" if conf is not None else ""
        source = "trained model" if trained else "fallback heuristic"
        parts.append(f"Age: {suggestions['age_label'].title()}{suffix} via {source}")
    if parts:
        st.info(" | ".join(parts))


def build_input_row(preprocessor, metadata: dict, suggestions: dict | None = None) -> pd.DataFrame:
    suggestions = suggestions or {}
    cat_cols = metadata.get("categorical_features", [])
    num_cols = metadata.get("numeric_features", [])

    st.sidebar.header("Animal Intake Features")
    animal_options = ["Cat", "Dog"]
    default_animal_idx = 0
    if suggestions.get("intake_animal_type") in animal_options:
        default_animal_idx = animal_options.index(suggestions["intake_animal_type"])
    animal_type = st.sidebar.selectbox("Animal type", options=animal_options, index=default_animal_idx)
    # Populate color options from the cleaned dataset when available so inputs
    # match training categories (avoids variants like 'gray' vs 'grey').
    color = suggestions.get("intake_color", "Black")
    is_black_default = bool(suggestions.get("is_black_color", "Black".lower() in str(color).lower()))
    try:
        data_path = Path(config.DATA_DIR) / "austin_shelter_data_clean.csv"
        color_options = []
        if data_path.exists():
            _df = pd.read_csv(data_path, usecols=["intake_color"]).dropna()
            color_options = sorted({c.strip() for c in _df["intake_color"].unique() if isinstance(c, str) and c.strip()})
        # Fallback to preprocessor categories
        if not color_options and preprocessor is not None and "intake_color" in cat_cols:
            cat_transformer = preprocessor.named_transformers_["categorical"]
            cidx = cat_cols.index("intake_color")
            color_options = sorted(list(cat_transformer.categories_[cidx]))
        # Add an 'Other' choice to allow free text when needed
        if color_options:
            color_options = ["Other (specify)"] + color_options
            default_idx = 0
            if color in color_options:
                default_idx = color_options.index(color)
            elif "Black" in color_options:
                default_idx = color_options.index("Black")
            elif len(color_options) > 1:
                default_idx = 1
            color_choice = st.sidebar.selectbox("Color description", options=color_options, index=default_idx)
            if color_choice == "Other (specify)":
                color = st.sidebar.text_input("Color (specify)", value=color)
            else:
                color = color_choice
            is_black = st.sidebar.checkbox("Is black color?", value=is_black_default or ("black" in color.lower()))
        else:
            color = st.sidebar.text_input("Color description", value="Black")
            is_black = st.sidebar.checkbox("Is black color?", value=is_black_default or ("black" in color.lower()))
    except Exception:
        # On any failure, fall back to simple text input
        color = st.sidebar.text_input("Color description", value="Black")
        is_black = st.sidebar.checkbox("Is black color?", value=is_black_default or ("black" in color.lower()))
    sex = st.sidebar.selectbox(
        "Sex upon intake",
        options=["Unknown", "Intact Female", "Intact Male", "Neutered Male", "Spayed Female"],
        index=0,
    )
    # If we have a preprocessor, try to populate breed choices from training categories
    breed = suggestions.get("intake_breed", "Mixed")
    if "intake_breed" in cat_cols and preprocessor is not None:
        try:
            # Prefer to populate breed choices from the cleaned training dataset
            # so we can filter by `animal_type` (Cat vs Dog). This keeps the
            # breed dropdown relevant to the selected animal.
            data_path = Path(config.DATA_DIR) / "austin_shelter_data_clean.csv"
            breeds_sorted = []
            if data_path.exists():
                try:
                    df = pd.read_csv(data_path, usecols=["intake_animal_type", "intake_breed"])
                    df = df.dropna(subset=["intake_breed", "intake_animal_type"])
                    # Filter to selected animal type (case-insensitive match)
                    sel = df["intake_animal_type"].str.lower() == animal_type.lower()
                    breeds = df.loc[sel, "intake_breed"].unique().tolist()
                    breeds_sorted = sorted({b.strip() for b in breeds if isinstance(b, str) and b.strip()})
                except Exception:
                    breeds_sorted = []

            # If we couldn't find breeds from the dataset, fall back to preprocessor categories
            if not breeds_sorted:
                cat_transformer = preprocessor.named_transformers_["categorical"]
                # find index of intake_breed in the categorical columns list
                bidx = cat_cols.index("intake_breed")
                breeds = list(cat_transformer.categories_[bidx])
                breeds_sorted = sorted(breeds)

            if breed in breeds_sorted:
                default_idx = breeds_sorted.index(breed)
            elif "Mixed" in breeds_sorted:
                default_idx = breeds_sorted.index("Mixed")
            else:
                default_idx = 0
            # Present only the breeds relevant to the selected animal type
            breed = st.sidebar.selectbox("Breed", options=breeds_sorted, index=default_idx)
        except Exception:
            # Fallback to free-text if anything goes wrong
            breed = st.sidebar.text_input("Breed (optional)", value="Mixed")
    else:
        breed = st.sidebar.text_input("Breed (optional)", value="Mixed")

    st.sidebar.header("Intake Context")
    # Use a season selectbox (spring/summer/fall/winter) instead of a month slider.
    season_default = suggestions.get("intake_season", None)
    season_options = ["spring", "summer", "fall", "winter"]
    season_index = season_options.index(season_default) if season_default in season_options else 1
    season = st.sidebar.selectbox("Intake season (by season)", options=season_options, index=season_index)
    # Map seasons to representative months for numeric features used by the model
    season_to_month = {"spring": 5, "summer": 7, "fall": 9, "winter": 1}
    month = season_to_month.get(season, 6)
    weekend_default = bool(suggestions.get("weekend_intake", False))
    weekend = st.sidebar.checkbox("Weekend intake", value=weekend_default)
    age_default = float(suggestions.get("age_years", 3))
    age_default = min(max(age_default, 0), 20)
    age_years = st.sidebar.slider("Approx age (years)", 0.0, 20.0, float(age_default))
    name = st.sidebar.text_input("Name (leave blank if unnamed)", value="Luna")

    is_senior = int(age_years >= 7)
    # kitten season roughly corresponds to May-Sep
    kitten_season = int(month in [5, 6, 7, 8, 9])

    defaults = {col: 0 for col in cat_cols + num_cols}
    defaults.update(
        {
            "intake_animal_type": animal_type,
            "intake_color": color,
            "intake_breed": breed,
            "intake_sex_upon_intake": sex,
            "intake_month": month,
            # Store the season string from the selectbox (keeps feature consistent)
            "intake_season": season if 'season' in locals() else month_to_season(month),
            "weekend_intake": int(weekend),
            "is_black_color": int(is_black or ("black" in color.lower())),
            "name_length": len(name.strip()),
            "has_name": int(bool(name.strip())),
            "is_senior": is_senior,
            "kitten_season": kitten_season,
        }
    )

    ordered = {col: defaults.get(col, 0) for col in cat_cols + num_cols}

    # Ensure the intake animal type is always present in the returned row so
    # downstream code can rely on it for UI-driven defaults and for
    # potential stratification inference even when it wasn't explicitly
    # listed in `categorical_features` in the metadata.
    if "intake_animal_type" not in ordered:
        ordered["intake_animal_type"] = defaults.get("intake_animal_type", animal_type)

    # Ensure strata column (if any) is present in the returned DataFrame so
    # downstream code (e.g., lifelines predict) that expects stratification
    # can find the column. Some model metadata may specify a strata column
    # that is not part of the explicit `categorical_features` list.
    strata_col = metadata.get("strata")
    if strata_col and strata_col not in ordered:
        # Default to intake_animal_type value when relevant; otherwise use
        # the prepared defaults mapping (or 0 if missing).
        # NOTE: Lifelines requires the strata column to be present when the
        # model was trained with a `strata` argument. We set the strata value
        # here to match the UI selection for `intake_animal_type` (a string)
        # so predictions are grouped consistently with training; for other
        # strata we fall back to the numeric default (or 0) used elsewhere.
        if strata_col == "intake_animal_type":
            ordered[strata_col] = defaults.get(strata_col, animal_type)
        else:
            ordered[strata_col] = defaults.get(strata_col, 0)

    return pd.DataFrame([ordered])


def transform_for_model(preprocessor, input_df: pd.DataFrame, strata_col: str | None):
    transformed = preprocessor.transform(input_df)
    feature_names = list(preprocessor.get_feature_names_out())
    features_df = pd.DataFrame(transformed, columns=feature_names)
    if strata_col:
        features_df[strata_col] = input_df[strata_col].values
    return features_df


def predict_survival(cox_model, features_df: pd.DataFrame):
    times = np.linspace(0, config.PREDICTION_HORIZON_DAYS, 200)
    survival_df = cox_model.predict_survival_function(features_df, times=times)
    series = survival_df.iloc[:, 0]
    # numpy removed/deprecated `trapz` in some newer versions; prefer `trapezoid` when available.
    # Prefer `trapz` if available; otherwise, prefer `trapezoid`. Avoid direct attribute access
    # that may raise AttributeError in some numpy builds by checking with `hasattr` first.
    # Prefer `trapezoid` (newer API) to avoid deprecation warnings when available.
    if hasattr(np, "trapezoid"):
        expected_los = np.trapezoid(series.values, times)
    elif hasattr(np, "trapz"):
        expected_los = np.trapz(series.values, times)
    else:
        from scipy.integrate import trapezoid as _sp_trapezoid

        expected_los = _sp_trapezoid(series.values, times)
    return times, series, expected_los


def render_survival_plot(times, survival_series):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=times, y=survival_series, mode="lines", name="Survival"))
    fig.update_layout(
        title="Predicted Survival Curve",
        xaxis_title="Days from intake",
        yaxis_title="Survival probability",
        template="plotly_white",
    )
    # `use_container_width` deprecated; prefer `width='stretch'` for full-width charts
    st.plotly_chart(fig, width="stretch")


def hazard_ratio_table(cox_model):
    # Lifelines summary may vary across versions: the feature names can be in
    # the index (named 'index' or with another name like 'covariate'), or in a
    # column. Column names for hazard ratio and p-values may also vary. Build
    # a normalized table with columns: feature, hazard_ratio, p_value.
    raw = cox_model.summary.copy()
    reset = raw.reset_index()

    # identify which column holds the feature name
    feature_col = None
    for candidate in ("feature", "index", "covariate", "variable"):
        if candidate in reset.columns:
            feature_col = candidate
            break
    if feature_col is None:
        # pick the first non-stat column (not a common numeric stat)
        stat_like = {"exp(coef)", "p", "p-value", "coef", "se(coef)", "z", "lower 95%", "upper 95%"}
        for c in reset.columns:
            if c not in stat_like:
                feature_col = c
                break
    if feature_col is None:
        # as a last resort, fallback to the first column
        feature_col = reset.columns[0]

    # Try to find hazard ratio and p-value columns; otherwise compute them
    hazard_col = next((c for c in reset.columns if "exp" in c or "hazard" in c.lower()), None)
    p_col = next((c for c in reset.columns if c == "p" or "p-value" in c.lower() or c.lower().startswith("p")), None)

    summary = reset.rename(columns={feature_col: "feature"}).copy()
    if hazard_col:
        summary = summary.rename(columns={hazard_col: "hazard_ratio"})
    elif "coef" in summary.columns:
        summary["hazard_ratio"] = np.exp(summary["coef"])
    else:
        summary["hazard_ratio"] = np.nan

    if p_col:
        summary = summary.rename(columns={p_col: "p_value"})
    elif "p" in summary.columns:
        summary = summary.rename(columns={"p": "p_value"})
    else:
        summary["p_value"] = np.nan

    # Filter to breed-related features only (features created from intake_breed)
    breed_rows = summary[summary["feature"].astype(str).str.lower().str.contains("intake_breed")].copy()
    if not breed_rows.empty:
        # Clean feature name to extract the breed label for readability
        breed_rows["breed"] = breed_rows["feature"].astype(str).str.replace(r".*intake_breed_", "", regex=True)
        breed_rows = breed_rows[["breed", "hazard_ratio", "p_value"]].reset_index(drop=True)
        st.subheader("Breed-specific Hazard Ratios")
        st.dataframe(breed_rows)
    else:
        st.subheader("Hazard Ratios")
        st.dataframe(summary)





def main():
    st.title("Time-to-Home Survival App")
    st.markdown(
        "Predict shelter length of stay using a Cox proportional hazards model trained on Austin Animal Center data."
    )

    preprocessor, cox_model, metadata, model_name = load_artifacts()
    # Primary source of truth for stratification is model metadata. However,
    # older artifacts may have `strata` omitted from metadata while the
    # fitted `CoxPHFitter` still expects a strata column (e.g.,
    # 'intake_animal_type'). If metadata lacks a `strata` entry, attempt to
    # infer it from the loaded model so we don't omit the required column
    # and trigger a KeyError during prediction.
    strata_col = metadata.get("strata")
    if not strata_col:
        model_strata = getattr(cox_model, "strata", None)
        if model_strata:
            # model_strata may be a single string or a list-like of strings;
            # prefer the first string name when available.
            if isinstance(model_strata, str):
                strata_col = model_strata
            else:
                try:
                    first = list(model_strata)[0]
                    if isinstance(first, str):
                        strata_col = first
                except Exception:
                    # If we can't infer a usable name, leave as None and
                    # allow downstream code to raise a clear error if
                    # lifelines truly requires a more complex structure.
                    strata_col = None

    st.sidebar.success(f"Loaded model: {model_name}")
    if "vision_suggestions" not in st.session_state:
        st.session_state["vision_suggestions"] = {}

    suggestions = st.session_state.get("vision_suggestions", {})
    uploaded = st.sidebar.file_uploader("Upload an animal photo (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if uploaded:
        image = Image.open(uploaded).convert("RGB")
        # Replace deprecated `use_column_width` with `width='stretch'` to fill sidebar
        st.sidebar.image(image, caption="Uploaded image", width="stretch")
        if st.sidebar.button("Extract features from image", type="primary"):
            with st.spinner("Extracting breed, color, and age cues..."):
                st.session_state["vision_suggestions"] = extract_features_from_image(image)
            suggestions = st.session_state["vision_suggestions"]
            st.sidebar.success("Image-derived features applied. You can override any field below.")

    if suggestions:
        render_image_suggestions(suggestions)

    input_df = build_input_row(preprocessor, metadata, suggestions)
    features_df = transform_for_model(preprocessor, input_df, strata_col)

    times, survival_series, expected_los = predict_survival(cox_model, features_df)
    st.metric("Expected length of stay (days)", f"{expected_los:.1f}")
    render_survival_plot(times, survival_series)

    hazard_ratio_table(cox_model)


if __name__ == "__main__":
    main()
