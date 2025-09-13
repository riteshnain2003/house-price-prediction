# 🏠 Housing Price Predictor — Streamlit App

This app turns your notebook workflow into an interactive web UI:
- Stratified split on `median_income` (5 income categories)
- Robust preprocessing with `SimpleImputer` + `StandardScaler` and `OneHotEncoder`
- Random Forest model with tunable hyperparameters
- Cross-validated RMSE and test set metrics
- Single & batch predictions, with downloads
- EDA (schema, missing values, distributions, correlation)

## 🚀 Quickstart

1) **Create a virtual environment (recommended)**
```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS/Linux
source .venv/bin/activate
```

2) **Install dependencies**
```bash
pip install -r requirements.txt
```

3) **Place your data**
- If you have the California housing-style CSV, rename/place it as `housing.csv` in the same folder, **or**
- Use the sidebar to **Upload CSV** when the app is running.

Your CSV should include:
- Target column: `median_house_value`
- Stratification column: `median_income`
- Categorical column (optional): `ocean_proximity`
- Other numeric features (e.g., longitude, latitude, room counts, population, households, etc.)

4) **Run the app**
```bash
streamlit run app.py
```

5) **Train & Predict**
- Go to **Train & Evaluate**, adjust hyperparameters, and train.
- Save `pipeline.pkl` and `model.pkl` with the provided download buttons.
- Go to **Predict** for single or batch predictions.

## 📝 Notes

- The original notebook had `StandardScaler` before `SimpleImputer` in the numeric pipeline, which can break when NaNs exist. This app safely uses `SimpleImputer` ➜ `StandardScaler`.
- Cross-validation is reported as RMSE (lower is better).

## 📦 Files

- `app.py` — Streamlit user interface
- `requirements.txt` — dependencies
- `.streamlit/config.toml` — light theme & colors
- `README.md` — these instructions
"# house-price-prediction" 
