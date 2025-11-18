import pandas as pd
from predict_utils import predict_xgb_row


def run_test():
    row = pd.DataFrame([{
        "city": "sj",
        "year": 2025,
        "weekofyear": 20,
        "reanalysis_air_temp_k": 302.0,
        "reanalysis_specific_humidity_g_per_kg": 15.0,
        "station_avg_temp_c": 28.0,
        "station_precip_mm": 50.0
    }])

    p1 = predict_xgb_row(row, do_log=True)
    p2 = predict_xgb_row(row, do_log=True)

    print("Prediction 1:", p1)
    print("Prediction 2:", p2)

    if p1 != p2:
        print("Test FAILED: predictions differ")
        raise SystemExit(2)
    else:
        print("Test PASSED: deterministic predictions")


if __name__ == '__main__':
    run_test()
