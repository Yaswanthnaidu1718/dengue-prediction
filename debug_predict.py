import pandas as pd
import numpy as np
import joblib
import xgboost as xgb
import traceback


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
        # if column missing in the incoming row, pandas will create it as NaN
        if col not in df.columns:
            df[col] = np.nan
        for lag in [1, 2, 3]:
            df[f"{col}_lag{lag}"] = df[col].shift(lag)
        df[f"{col}_roll7"] = df[col].rolling(7, min_periods=1).mean()

    return df


def main():
    try:
        print("Loading model and scaler...")
        model = joblib.load("xgb_sj_optuna.model")
        scaler = joblib.load("scaler_sj.pkl")
        print("Model type:", type(model))
        print("Has predict?:", hasattr(model, "predict"))

        # load training tail to reconstruct lags
        tf = pd.read_csv("dengue_features_train.csv")
        tl = pd.read_csv("dengue_labels_train.csv")
        df = pd.merge(tf, tl, on=["city", "year", "weekofyear"], how="inner")
        df = df[df["city"] == "sj"].reset_index(drop=True)
        df.fillna(df.median(numeric_only=True), inplace=True)

        df = add_features(df)
        df["prev_cases_1"] = df["total_cases"].shift(1).fillna(0)
        df["prev_cases_2"] = df["total_cases"].shift(2).fillna(0)
        df.fillna(df.median(numeric_only=True), inplace=True)

        X_cols = df.drop(columns=["city", "week_start_date", "total_cases"]).columns.tolist()
        print("Number of features expected:", len(X_cols))

        # build a sample input (same structure as Streamlit UI provides)
        row = pd.DataFrame([{
            "city": "sj",
            "year": 2025,
            "weekofyear": 20,
            "reanalysis_air_temp_k": 302.0,
            "reanalysis_specific_humidity_g_per_kg": 15.0,
            "station_avg_temp_c": 28.0,
            "station_precip_mm": 50.0
        }])

        # prepare input copy of logic
        last1 = df["total_cases"].iloc[-1]
        last2 = df["total_cases"].iloc[-2]

        temp = df.tail(12).copy()
        row2 = row.copy()
        row2["total_cases"] = last1
        temp = pd.concat([temp, row2], ignore_index=True)

        temp = add_features(temp)
        temp.loc[temp.index[-1], "prev_cases_1"] = last1
        temp.loc[temp.index[-1], "prev_cases_2"] = last2
        temp.fillna(temp.median(numeric_only=True), inplace=True)

        final = temp.tail(1)[X_cols]
        X_scaled = scaler.transform(final)

        print("Final feature vector shape:", final.shape)
        print("Scaled vector shape:", X_scaled.shape)

        # print a few feature names and values for inspection
        for n, v in zip(X_cols[:12], X_scaled[0][:12]):
            print(f"{n}: {v}")

        print('\nRunning repeated predictions (10x)...')
        preds = []
        for i in range(10):
            try:
                # try predicting as if model is a Booster
                dmat = xgb.DMatrix(X_scaled)
                p1 = None
                try:
                    p1 = model.predict(dmat)
                except Exception as e:
                    p1 = f"predict(DMatrix) failed: {e}"

                # try predicting as if model is sklearn wrapper
                p2 = None
                try:
                    p2 = model.predict(X_scaled)
                except Exception as e:
                    p2 = f"predict(array) failed: {e}"

                preds.append((p1, p2))
                print(f"iter {i}: predict(DMatrix)={p1} | predict(array)={p2}")
            except Exception:
                traceback.print_exc()

        print('\nUnique raw outputs:')
        print(set([tuple(x[0]) if isinstance(x[0], (list, np.ndarray)) else x[0] for x in preds]))
        print('Unique sklearn-array outputs:')
        print(set([tuple(x[1]) if isinstance(x[1], (list, np.ndarray)) else x[1] for x in preds]))

    except Exception:
        traceback.print_exc()


if __name__ == '__main__':
    main()
