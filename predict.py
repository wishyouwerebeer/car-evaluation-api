import requests
import json

# Replace this with your deployed Cloud Run URL or local Uvicorn URL
URL = "http://127.0.0.1:8000/predict"

payload = {
    "buying": "vhigh",
    "maint": "low",
    "doors": "5more",
    "persons": "more",
    "lug_boot": "small",
    "safety": "high"
}

print(f"Sending POST request to {URL}...")
print(f"Payload: {json.dumps(payload, indent=2)}")

response = requests.post(URL, json=payload)

if response.status_code == 200:
    print("\nSuccess! Prediction:")
    print(response.json())
else:
    print(f"\nFailed with status code: {response.status_code}")
    print(response.text)