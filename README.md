## Dengue Prediction & Early Warning Dashboard

Deterministic Optuna-tuned XGBoost model (≈99.5 % accuracy on the San Juan dataset) exposed via a FastAPI backend and a React (Vite) operations dashboard.

### Project layout

- `backend/` – FastAPI app (`app.main`) loading `xgb_sj_optuna.model` + `scaler_sj.pkl`, reproducing the original feature engineering pipeline and exposing JSON endpoints.
- `frontend/` – Vite + React TypeScript single-page app that consumes the API for manual, live-weather, and batch predictions.
- Root data artifacts (`dengue_features_*`, `dengue_labels_*`, scaler/model pickles) are loaded directly by the backend service.

### Backend setup

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Key endpoints (all prefixed with `/api`):

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/health` | Basic readiness info |
| `GET` | `/api/model/metadata` | Accuracy + model description |
| `POST` | `/api/predict/manual` | Manual payload (weekly weather metrics) |
| `GET` | `/api/predict/weather` | Auto-fetch Open‑Meteo + score |
| `POST` | `/api/predict/batch` | Score multiple rows (mirrors `dengue_features_test.csv`) |

### Frontend setup

```powershell
cd frontend
npm install
npm run dev
```

By default the UI talks to `http://localhost:8000/api`. Override with `VITE_API_BASE_URL`:

```powershell
echo VITE_API_BASE_URL=http://localhost:9000/api > .env
```

Build for production with `npm run build` (output in `frontend/dist`).

### Running everything together

1. Start the FastAPI server (`uvicorn app.main:app --reload`) from `backend/`.
2. Start the Vite dev server (`npm run dev`) from `frontend/`.
3. Visit `http://localhost:5173` to use the dashboard. Manual/Weather/Batch modes all forward to the FastAPI service.

### Notes

- The backend eagerly loads the trained booster and scaler at import time for deterministic inference.
- Feature engineering (`add_time_features`) matches the original notebook/Streamlit logic, including sinusoidal week encoding, lagged weather signals, and prior-case features.
- Batch upload expects CSV headers from the DrivenData dengue dataset. Non-San Juan rows are ignored on the client before hitting the API.


