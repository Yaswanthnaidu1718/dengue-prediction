"""
Test batch API endpoint with detailed logging
"""
import requests
import json

# Test with exact data from sample CSV
test_rows = [
    {
        "year": 2025,
        "weekofyear": 1,
        "reanalysis_air_temp_k": 298.492857143,
        "reanalysis_specific_humidity_g_per_kg": 15.9185714286,
        "station_avg_temp_c": 26.5285714286,
        "station_precip_mm": 75.2
    },
    {
        "year": 2025,
        "weekofyear": 2,
        "reanalysis_air_temp_k": 298.475714286,
        "reanalysis_specific_humidity_g_per_kg": 15.7914285714,
        "station_avg_temp_c": 26.0714285714,
        "station_precip_mm": 34.3
    }
]

payload = {"rows": test_rows}

print("=" * 60)
print("BATCH PREDICTION TEST")
print("=" * 60)
print(f"\nPayload rows: {len(payload['rows'])}")
print(f"\nFirst row:")
print(json.dumps(payload['rows'][0], indent=2))

try:
    response = requests.post(
        'http://127.0.0.1:8000/api/predict/batch',
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"\nStatus Code: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ SUCCESS")
        result = response.json()
        print(f"\nPredictions received: {len(result['predictions'])}")
        for i, pred in enumerate(result['predictions']):
            print(f"  Row {i+1}: Year={pred['year']}, Week={pred['weekofyear']}, Cases={pred['predicted_cases']}, Risk={pred['risk_level']}")
    else:
        print("❌ FAILED")
        print(f"\nError Response:")
        print(json.dumps(response.json(), indent=2))
        
except Exception as e:
    print(f"❌ Exception: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
