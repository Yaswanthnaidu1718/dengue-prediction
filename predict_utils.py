import pandas as pd
import numpy as np
import joblib
import xgboost as xgb
import logging
import datetime


# configure file logger for prediction traces
logger = logging.getLogger("predict_debug")
logger.setLevel(logging.INFO)
fh = logging.FileHandler("predict_debug.log")
fh.setLevel(logging.INFO)
formatter = logging.Formatter("%(asctime)s %(message)s")
fh.setFormatter(formatter)
if not logger.handlers:
    logger.addHandler(fh)


def add_features(df):
    df = df.copy()
    df["weekofyear_sin"] = np.sin(2 * np.pi * df["weekofyear"] / 52)
    df["weekofyear_cos"] = np.cos(2 * np.pi * df["weekofyear"] / 52)

    weather_cols = [
        "reanalysis_air_temp_k", "reanalysis_avg_temp_k",
        "reanalysis_specific_humidity_g_per_kg",
        "station_avg_temp_c", "station_precip_mm"
    ]

    for col in weather_cols:
        if col not in df.columns:
            df[col] = np.nan
        for lag in [1, 2, 3]:
            df[f"{col}_lag{lag}"] = df[col].shift(lag)
        df[f"{col}_roll7"] = df[col].rolling(7, min_periods=1).mean()

    return df


# Load model, scaler and training tail once
model: xgb.Booster = joblib.load("xgb_sj_optuna.model")
scaler = joblib.load("scaler_sj.pkl")

_tf = pd.read_csv("dengue_features_train.csv")
_tl = pd.read_csv("dengue_labels_train.csv")
_DF = pd.merge(_tf, _tl, on=["city", "year", "weekofyear"], how="inner")
_DF = _DF[_DF["city"] == "sj"].reset_index(drop=True)
_DF.fillna(_DF.median(numeric_only=True), inplace=True)
_DF = add_features(_DF)
_DF["prev_cases_1"] = _DF["total_cases"].shift(1).fillna(0)
_DF["prev_cases_2"] = _DF["total_cases"].shift(2).fillna(0)
_DF.fillna(_DF.median(numeric_only=True), inplace=True)

X_COLS = _DF.drop(columns=["city", "week_start_date", "total_cases"]).columns.tolist()


def prepare_input(row: pd.DataFrame):
    """Recreate the same lag/rolling derivation used at training time and return scaled float32 array."""
    last1 = _DF["total_cases"].iloc[-1]
    last2 = _DF["total_cases"].iloc[-2]

    temp = _DF.tail(12).copy()
    row2 = row.copy()
    row2["total_cases"] = last1
    temp = pd.concat([temp, row2], ignore_index=True)

    temp = add_features(temp)
    temp.loc[temp.index[-1], "prev_cases_1"] = last1
    temp.loc[temp.index[-1], "prev_cases_2"] = last2
    temp.fillna(temp.median(numeric_only=True), inplace=True)

    final = temp.tail(1)[X_COLS]
    transformed = scaler.transform(final)
    return np.asarray(transformed, dtype=np.float32)


def predict_xgb_row(row: pd.DataFrame, do_log: bool = True):
    """Predict integer case count and optionally log detailed trace to `predict_debug.log`.

    `row` should be a single-row DataFrame with the same raw input columns used in the Streamlit app
    (city, year, weekofyear, reanalysis_air_temp_k, reanalysis_specific_humidity_g_per_kg,
    station_avg_temp_c, station_precip_mm).
    """
    X = prepare_input(row)
    dmat = xgb.DMatrix(X)
    raw = model.predict(dmat)[0]
    raw_val = float(raw)
    pred_cases = int(max(0, round(np.expm1(raw_val))))

    if do_log:
        try:
            scaled_list = [float(round(float(v), 6)) for v in X.reshape(-1).tolist()]
            logger.info("INPUT_ROW=%s | SCALED=%s | RAW=%s | CASES=%s", row.to_dict(orient="records")[0], scaled_list, raw_val, pred_cases)
        except Exception:
            logger.exception("Failed to write predict_debug log entry")

    return pred_cases


if __name__ == "__main__":
    # quick smoke check
    sample = pd.DataFrame([{
        "city": "sj",
        "year": 2025,
        "weekofyear": 20,
        "reanalysis_air_temp_k": 302.0,
        "reanalysis_specific_humidity_g_per_kg": 15.0,
        "station_avg_temp_c": 28.0,
        "station_precip_mm": 50.0
    }])
    print("Sample prediction:", predict_xgb_row(sample))
