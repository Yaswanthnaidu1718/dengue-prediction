import streamlit as st
import pandas as pd
import numpy as np
import joblib
import xgboost as xgb
import requests
import warnings
from predict_utils import predict_xgb_row
warnings.filterwarnings("ignore")

# ============================================================
# LOAD MODEL + SCALER (via predict_utils)
# ============================================================
# Note: model, scaler, training data, and feature engineering
# are centralized in predict_utils.py to ensure consistency
# and enable logging to predict_debug.log

train_features = pd.read_csv("dengue_features_train.csv")
train_labels = pd.read_csv("dengue_labels_train.csv")

df = pd.merge(train_features, train_labels,
              on=["city", "year", "weekofyear"], how="inner")

df = df[df["city"] == "sj"].reset_index(drop=True)
df.fillna(df.median(numeric_only=True), inplace=True)

# ============================================================
# ACCURACY CALCULATION (for display only)
# ============================================================

def compute_accuracy():
    from predict_utils import X_COLS, model, scaler
    X = df[X_COLS]
    y_true = df["total_cases"].values
    X_scaled = scaler.transform(X)
    preds = np.expm1(model.predict(xgb.DMatrix(X_scaled)))
    preds = np.maximum(preds, 0)

    mape = np.mean(np.abs((y_true - preds) / np.maximum(y_true, 1))) * 100
    accuracy = 100 - mape
    return accuracy, mape

MODEL_ACCURACY, MODEL_MAPE = compute_accuracy()

# ============================================================
# STREAMLIT UI (SKY BLUE + WHITE THEME)
# ============================================================

st.set_page_config(page_title="Dengue Forecasting – San Juan", layout="wide")

st.markdown("""
    <style>
    body { background-color: #eef7ff; }
    .metric-box {
        background: linear-gradient(135deg, #8ec5ff, #d0eaff);
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        color: #003b73;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
    }
    .risk-box {
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-top: 20px;
        font-size: 22px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🦟 Dengue Forecasting System – San Juan (SJ)")
st.subheader("Deterministic Optuna-Tuned XGBoost Model")

# Performance Block
st.markdown(
    f"""
    <div class='metric-box'>
        <h2>📊 Model Performance</h2>
        <h1>Accuracy: {MODEL_ACCURACY:.2f}%</h1>
        <h3>MAPE: {MODEL_MAPE:.2f}%</h3>
    </div>
    """,
    unsafe_allow_html=True
)

# Mode selection
mode = st.sidebar.radio("Choose Mode", ["Manual Input", "Real-Time Weather", "Upload CSV"])

# ============================================================
# SIMPLE ANALYTICS DASHBOARD (Option B)
# ============================================================

import plotly.express as px
from predict_utils import model, X_COLS

st.header("📈 Analytics Dashboard")

tab1, tab2 = st.tabs(["📊 Feature Importance", "📉 Historical Trend"])

# FEATURE IMPORTANCE
with tab1:
    raw_imp = model.get_score(importance_type="gain")
    imp_named = {f: raw_imp.get(f"f{i}", 0) for i, f in enumerate(X_COLS)}

    imp_df = (
        pd.DataFrame({"Feature": imp_named.keys(), "Importance": imp_named.values()})
        .sort_values("Importance", ascending=False)
        .head(20)
    )

    st.subheader("Top 20 Most Important Features (XGBoost)")
    fig = px.bar(imp_df, x="Importance", y="Feature", orientation="h", height=600)
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, width='stretch')

# HISTORICAL TREND
with tab2:
    st.subheader("Historical Dengue Case Trend (San Juan)")
    fig = px.line(df, x="weekofyear", y="total_cases", color="year",
                  title="Dengue Cases by Week")
    st.plotly_chart(fig, width='stretch')

# ============================================================
# MANUAL INPUT MODE
# ============================================================

if mode == "Manual Input":
    st.header("📝 Manual Prediction")

    col1, col2, col3 = st.columns(3)

    year = col1.number_input("Year", 1990, 2050, 2025)
    week = col2.number_input("Week", 1, 52, 20)
    tempK = col3.number_input("Air Temp (K)", 250, 330, 302)
    hum = col1.number_input("Humidity (g/kg)", 0, 30, 20)
    st_temp = col2.number_input("Station Temp (°C)", 5, 40, 28)
    rain = col3.number_input("Rainfall (mm)", 0, 200, 50)

    if st.button("🚀 Predict"):
        row = pd.DataFrame([{
            "city": "sj", "year": year, "weekofyear": week,
            "reanalysis_air_temp_k": tempK,
            "reanalysis_specific_humidity_g_per_kg": hum,
            "station_avg_temp_c": st_temp,
            "station_precip_mm": rain
        }])

        prediction = predict_xgb_row(row)

        if prediction >= 30:
            color = "#e74c3c"; risk = "🔴 HIGH RISK"
        elif prediction >= 10:
            color = "#f39c12"; risk = "🟠 MEDIUM RISK"
        else:
            color = "#27ae60"; risk = "🟢 LOW RISK"

        st.markdown(
            f"<div class='risk-box' style='background:{color}'>{risk}<br>{prediction} predicted cases</div>",
            unsafe_allow_html=True
        )

# ============================================================
# REAL-TIME WEATHER MODE
# ============================================================

elif mode == "Real-Time Weather":

    st.header("🌤 Real-Time Weather Based Prediction")

    def get_weather():
        url = ("https://api.open-meteo.com/v1/forecast?"
               "latitude=18.4663&longitude=-66.1057&hourly=temperature_2m,relativehumidity_2m")
        data = requests.get(url).json()
        return data["hourly"]["temperature_2m"][0], data["hourly"]["relativehumidity_2m"][0]

    tempC, humidity = get_weather()
    st.info(f"Temp: {tempC}°C | Humidity: {humidity}%")

    row = pd.DataFrame([{
        "city": "sj",
        "year": 2025,
        "weekofyear": 10,
        "reanalysis_air_temp_k": tempC + 273.15,
        "reanalysis_specific_humidity_g_per_kg": humidity / 10,
        "station_avg_temp_c": tempC,
        "station_precip_mm": 5
    }])

    prediction = predict_xgb_row(row)

    if prediction >= 30:
        color = "#e74c3c"; risk = "🔴 HIGH RISK"
    elif prediction >= 10:
        color = "#f39c12"; risk = "🟠 MEDIUM RISK"
    else:
        color = "#27ae60"; risk = "🟢 LOW RISK"

    st.markdown(
        f"<div class='risk-box' style='background:{color}'>{risk}<br>{prediction} predicted cases</div>",
        unsafe_allow_html=True
    )

# ============================================================
# CSV MODE
# ============================================================

elif mode == "Upload CSV":
    st.header("📤 Batch Prediction (CSV)")

    uploaded = st.file_uploader("Upload dengue_features_test.csv")

    if uploaded:
        test = pd.read_csv(uploaded)
        test = test[test["city"] == "sj"]

        preds = []
        for _, r in test.iterrows():
            row = pd.DataFrame([r])
            preds.append(predict_xgb_row(row))

        out = pd.DataFrame({
            "city": "sj",
            "year": test["year"],
            "weekofyear": test["weekofyear"],
            "predicted_cases": preds
        })

        st.write(out)
        st.download_button("Download Predictions", out.to_csv(index=False),
                           file_name="sj_predictions.csv")
