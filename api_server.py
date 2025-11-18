"""
FastAPI backend for dengue prediction system.
Provides REST endpoints for manual, weather-based, and batch predictions.
Logs all predictions to predict_debug.log.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import numpy as np
from typing import List
from predict_utils import predict_xgb_row

app = FastAPI(title="Dengue Forecast API", version="1.0")

# Enable CORS for dashboard (localhost:5173 or 5174)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://127.0.0.1:5173", "http://127.0.0.1:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


class ManualPredictionRequest(BaseModel):
    """Input schema for manual prediction."""
    year: int
    weekofyear: int
    reanalysis_air_temp_k: float
    reanalysis_specific_humidity_g_per_kg: float
    station_avg_temp_c: float
    station_precip_mm: float


class PredictionResponse(BaseModel):
    """Output schema for predictions."""
    predicted_cases: int
    risk_level: str  # LOW, MEDIUM, HIGH
    raw_value: float


class WeatherPredictionRequest(BaseModel):
    """Input for real-time weather prediction."""
    temp_celsius: float
    humidity_percent: float
    rainfall_mm: float = 5.0


class BatchPredictionRequest(BaseModel):
    """Input for batch predictions."""
    rows: List[ManualPredictionRequest]


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "message": "Dengue Forecast API is running"}


@app.post("/api/predict/manual", response_model=PredictionResponse)
def predict_manual(req: ManualPredictionRequest):
    """
    Manual prediction endpoint.
    Accepts raw input and returns case count + risk level.
    """
    try:
        row = pd.DataFrame([{
            "city": "sj",
            "year": req.year,
            "weekofyear": req.weekofyear,
            "reanalysis_air_temp_k": req.reanalysis_air_temp_k,
            "reanalysis_specific_humidity_g_per_kg": req.reanalysis_specific_humidity_g_per_kg,
            "station_avg_temp_c": req.station_avg_temp_c,
            "station_precip_mm": req.station_precip_mm
        }])

        # Call predict_xgb_row which logs to predict_debug.log
        cases = predict_xgb_row(row, do_log=True)

        # Assign risk level
        if cases >= 30:
            risk = "HIGH"
        elif cases >= 10:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        return PredictionResponse(
            predicted_cases=cases,
            risk_level=risk,
            raw_value=float(cases)
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {str(e)}")


@app.post("/api/predict/weather", response_model=PredictionResponse)
def predict_weather(req: WeatherPredictionRequest):
    """
    Real-time weather-based prediction.
    Converts live temperature/humidity to model input format.
    """
    try:
        from datetime import datetime
        now = datetime.now()
        week = now.isocalendar()[1]
        year = now.year

        row = pd.DataFrame([{
            "city": "sj",
            "year": year,
            "weekofyear": week,
            "reanalysis_air_temp_k": req.temp_celsius + 273.15,
            "reanalysis_specific_humidity_g_per_kg": req.humidity_percent / 10.0,
            "station_avg_temp_c": req.temp_celsius,
            "station_precip_mm": req.rainfall_mm
        }])

        cases = predict_xgb_row(row, do_log=True)

        if cases >= 30:
            risk = "HIGH"
        elif cases >= 10:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        return PredictionResponse(
            predicted_cases=cases,
            risk_level=risk,
            raw_value=float(cases)
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Weather prediction failed: {str(e)}")


@app.post("/api/predict/batch")
def predict_batch(req: BatchPredictionRequest):
    """
    Batch prediction endpoint.
    Accepts multiple rows and returns predictions for each.
    """
    try:
        import sys
        print(f"DEBUG: Received batch request with {len(req.rows)} rows", file=sys.stderr)
        print(f"DEBUG: First row: {req.rows[0] if req.rows else 'empty'}", file=sys.stderr)
        
        results = []
        for item in req.rows:
            row = pd.DataFrame([{
                "city": "sj",
                "year": item.year,
                "weekofyear": item.weekofyear,
                "reanalysis_air_temp_k": item.reanalysis_air_temp_k,
                "reanalysis_specific_humidity_g_per_kg": item.reanalysis_specific_humidity_g_per_kg,
                "station_avg_temp_c": item.station_avg_temp_c,
                "station_precip_mm": item.station_precip_mm
            }])

            cases = predict_xgb_row(row, do_log=True)

            if cases >= 30:
                risk = "HIGH"
            elif cases >= 10:
                risk = "MEDIUM"
            else:
                risk = "LOW"

            results.append({
                "year": item.year,
                "weekofyear": item.weekofyear,
                "predicted_cases": cases,
                "risk_level": risk
            })

        return {"predictions": results}
    except Exception as e:
        import sys
        print(f"DEBUG: Batch error: {str(e)}", file=sys.stderr)
        raise HTTPException(status_code=400, detail=f"Batch prediction failed: {str(e)}")


@app.get("/api/analytics/model-info")
def model_info():
    """Return model metadata."""
    from predict_utils import X_COLS
    return {
        "model_type": "XGBoost Booster (Optuna-tuned)",
        "n_features": len(X_COLS),
        "features": X_COLS[:10],  # first 10 feature names
        "accuracy_threshold": 99.5
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
