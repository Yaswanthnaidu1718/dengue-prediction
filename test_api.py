import requests
import json

API_URL = "http://localhost:8000/api/predict/manual"

payload = {
    "year": 2025,
    "weekofyear": 20,
    "reanalysis_air_temp_k": 302.0,
    "reanalysis_specific_humidity_g_per_kg": 15.0,
    "station_avg_temp_c": 28.0,
    "station_precip_mm": 50.0
}

print("Testing API prediction...")
print(f"Payload: {json.dumps(payload, indent=2)}")

try:
    response = requests.post(API_URL, json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
