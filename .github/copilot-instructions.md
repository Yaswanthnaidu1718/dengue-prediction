# Dengue Prediction System - AI Coding Guidelines

## Project Overview
This is a **Dengue outbreak forecasting system** for San Juan, Puerto Rico using XGBoost (Optuna-tuned). The system achieves ~99.5% accuracy on historical data through deterministic feature engineering and lag-based temporal modeling.

**Architecture**: Streamlit UI (`app.py`) → XGBoost model + scaler (pickled) → predictions on weekly epidemiological/weather data.

## Critical Architecture Decisions

### Why XGBoost + Optuna?
- **Temporal dependency**: Dengue cases have strong week-to-week autocorrelation; XGBoost captures this through lagged features (`prev_cases_1`, `prev_cases_2`, weather lags 1-3 weeks)
- **Sinusoidal encoding**: Week-of-year is encoded as sin/cos to handle 52-week cyclicity (seasonal patterns)
- **Rolling averages**: 7-day rolling means smooth weather noise while preserving critical spikes

### Feature Engineering Pattern (in `add_features()`)
- **Always applied consistently** across training, testing, and inference
- Weather lags (1-3 weeks) capture delayed disease response to climate
- Must reconstruct lags on fresh input by appending to tail of training data before feature derivation
- See `prepare_input()` for the lag reconstruction pattern used in inference

### Data Flow
1. Load trained booster + scaler (deterministic, no retraining)
2. Input row (year, week, weather metrics) → add lags via rolling window from training tail
3. Scale features → predict → inverse-transform log prediction → clip to [0, ∞)

## Key Files & Their Role

| File | Purpose | Key Pattern |
|------|---------|-------------|
| `app.py` | Streamlit UI + full pipeline | Feature engineering matches training exactly; lag reconstruction via tail window |
| `xgb_sj_optuna.model` | Trained booster (pickled) | Optuna-tuned hyperparameters; deterministic predictions |
| `scaler_sj.pkl` | Fitted StandardScaler | Must transform features before model.predict() |
| `dengue_features_train.csv` | Training features (1990-2013) | Used to compute median fill + lag reconstruction |
| `dengue_labels_train.csv` | Training labels (total_cases) | Merged on [city, year, weekofyear] |

## Developer Workflows

### Adding a New Prediction Mode
1. Accept user input → construct a 1-row DataFrame with required weather columns
2. Pass to `prepare_input()` to handle lag reconstruction
3. Call `predict_xgb_row()` → returns integer case count
4. Assign risk level based on thresholds: ≥30 = HIGH (🔴), 10-29 = MEDIUM (🟠), <10 = LOW (🟢)
5. Display via risk-box styled div with case count

### Batch Predictions (CSV Upload)
- Filter to city="sj" before iterating (non-SJ rows ignored in production)
- Call `predict_xgb_row()` on each row
- Output format: [city, year, weekofyear, predicted_cases]

### Model Accuracy Verification
Run `compute_accuracy()` on training data to validate:
- Uses full training feature matrix + known labels
- MAPE metric drives risk thresholds
- Recompute only when retraining or verifying integrity

## Code Conventions

- **Imports**: Standard order (stdlib → pandas/numpy → xgboost/sklearn → streamlit)
- **Styling**: Sky blue + white theme via inline CSS; metric-box for KPIs, risk-box for predictions
- **Error handling**: Median fill for missing values (no NaN propagation); max(0, pred) to clip negative predictions
- **Plotting**: Use `plotly.express` for interactive dashboards; always set `height=600` for bar charts

## Integration Points

- **Real-time weather**: Open-Meteo API (free, no key) → fetch temp + humidity for current conditions
- **External data**: DrivenData dengue dataset format (preserved in train/test CSVs)
- **User modes**: Manual input, real-time weather fetch, or batch CSV upload (mutually exclusive)

## Common Pitfalls

1. **Forgetting lag reconstruction**: New input must use `prepare_input()`, not raw features
2. **Missing median fill**: NaN propagation breaks lag calculations
3. **Inconsistent feature order**: X_cols must match training feature matrix exactly
4. **Not filtering by city**: Batch mode must filter to "sj" before prediction
5. **Inverse transform error**: Predictions are log-scaled; use `np.expm1()` to recover case counts

## Testing & Validation

- Validate model loads without errors: `model.predict(xgb.DMatrix(test_X))`
- Verify scaler inverse transform: `np.expm1(pred) ∈ [0, max_historical_cases]`
- Check accuracy periodically via `compute_accuracy()` to catch data drift
- Ensure risk-box color assignment is monotonic (LOW < MEDIUM < HIGH by case count)
