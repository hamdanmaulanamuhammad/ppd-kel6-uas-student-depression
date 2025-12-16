#!/usr/bin/env python3
import json
import urllib.request

# Test Health Endpoint
print("=" * 50)
print("TEST 1: Health Check")
print("=" * 50)
req = urllib.request.Request("http://127.0.0.1:5001/health")
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read())
    print(json.dumps(data, indent=2))

# Test Home Endpoint
print("\n" + "=" * 50)
print("TEST 2: Home / Info")
print("=" * 50)
req = urllib.request.Request("http://127.0.0.1:5001/")
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read())
    print(json.dumps(data, indent=2))

# Test Prediction Endpoint
print("\n" + "=" * 50)
print("TEST 3: Prediction")
print("=" * 50)

# Load example data
with open('example_request.json', 'r') as f:
    input_data = json.load(f)

print("Input Data:")
print(json.dumps(input_data, indent=2))

# Make prediction request
req = urllib.request.Request(
    "http://127.0.0.1:5001/predict",
    data=json.dumps(input_data).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

with urllib.request.urlopen(req) as response:
    result = json.loads(response.read())
    print("\nPrediction Result:")
    print(json.dumps(result, indent=2))
    
    if result['success']:
        print("\n" + "=" * 50)
        print("HASIL PREDIKSI")
        print("=" * 50)
        print(f"Status: {result['label']}")
        print(f"Confidence: {result['confidence'] * 100:.1f}%")
        print(f"Probabilitas Tidak Depresi: {result['probability']['tidak_depresi'] * 100:.1f}%")
        print(f"Probabilitas Depresi: {result['probability']['depresi'] * 100:.1f}%")
