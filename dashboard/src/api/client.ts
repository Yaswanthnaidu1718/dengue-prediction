/**
 * API client for Dengue Forecast Backend
 * Communicates with FastAPI server running on localhost:8000
 */

const API_BASE_URL = 'http://127.0.0.1:8000';

export interface PredictionResponse {
  predicted_cases: number;
  risk_level: 'LOW' | 'MEDIUM' | 'HIGH';
  raw_value: number;
}

export interface ManualPredictionRequest {
  year: number;
  weekofyear: number;
  reanalysis_air_temp_k: number;
  reanalysis_specific_humidity_g_per_kg: number;
  station_avg_temp_c: number;
  station_precip_mm: number;
}

export interface WeatherPredictionRequest {
  temp_celsius: number;
  humidity_percent: number;
  rainfall_mm?: number;
}

/**
 * Health check - verify API is running
 */
export async function checkApiHealth() {
  try {
    const res = await fetch(`${API_BASE_URL}/health`);
    return res.ok;
  } catch {
    return false;
  }
}

/**
 * Manual prediction - send raw inputs and get case forecast
 */
export async function predictManual(req: ManualPredictionRequest): Promise<PredictionResponse> {
  const res = await fetch(`${API_BASE_URL}/api/predict/manual`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });

  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail || 'Manual prediction failed');
  }

  return res.json();
}

/**
 * Weather prediction - real-time weather based forecast
 */
export async function predictWeather(req: WeatherPredictionRequest): Promise<PredictionResponse> {
  const res = await fetch(`${API_BASE_URL}/api/predict/weather`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });

  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail || 'Weather prediction failed');
  }

  return res.json();
}

/**
 * Batch prediction - multiple rows at once
 */
export async function predictBatch(rows: ManualPredictionRequest[]) {
  const res = await fetch(`${API_BASE_URL}/api/predict/batch`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ rows }),
  });

  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail || 'Batch prediction failed');
  }

  return res.json();
}

/**
 * Get model metadata
 */
export async function getModelInfo() {
  const res = await fetch(`${API_BASE_URL}/api/analytics/model-info`);
  return res.json();
}
