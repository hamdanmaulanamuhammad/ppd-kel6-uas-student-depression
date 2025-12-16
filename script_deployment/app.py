from flask import Flask, request, jsonify
import joblib, json, re
import pandas as pd
import numpy as np
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = joblib.load('model/model_adaboost.pkl')
scaler = joblib.load('model/scaler.pkl')

with open('model/feature_columns.json') as f:
    feature_columns = json.load(f)

def preprocess_input(data):
    df = pd.DataFrame([data])

    if 'Financial Stress' in df:
        df['Financial Stress'] = pd.to_numeric(df['Financial Stress'], errors='coerce').fillna(3.0)

    if 'Sleep Duration' in df:
        df['Sleep Duration'] = df['Sleep Duration'].apply(
            lambda x: float(re.search(r"(\d+(\.\d+)?)", str(x)).group())
            if re.search(r"(\d+(\.\d+)?)", str(x)) else 7.0
        )

    nominal_cols = [
        'Gender', 'City', 'Profession', 'Dietary Habits', 'Degree',
        'Have you ever had suicidal thoughts ?',
        'Family History of Mental Illness'
    ]

    nominal_cols = [c for c in nominal_cols if c in df.columns]
    df = pd.get_dummies(df, columns=nominal_cols, drop_first=True)

    for col in feature_columns:
        if col not in df:
            df[col] = 0

    df = df[feature_columns]
    return scaler.transform(df)

@app.route('/')
def home():
    return jsonify({"message": "Student Depression Prediction API"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "model": "AdaBoost"})

@app.route('/debug', methods=['POST'])
def debug():
    """Endpoint untuk melihat bagaimana data diproses"""
    try:
        data = request.get_json()
        df = pd.DataFrame([data])
        
        # Simpan data original
        original = data.copy()
        
        # Proses Financial Stress
        if 'Financial Stress' in df:
            df['Financial Stress'] = pd.to_numeric(df['Financial Stress'], errors='coerce').fillna(3.0)
        
        # Proses Sleep Duration
        if 'Sleep Duration' in df:
            df['Sleep Duration'] = df['Sleep Duration'].apply(
                lambda x: float(re.search(r"(\d+(\.\d+)?)", str(x)).group())
                if re.search(r"(\d+(\.\d+)?)", str(x)) else 7.0
            )
        
        processed_before_encoding = df.to_dict('records')[0]
        
        # One-hot encoding
        nominal_cols = [
            'Gender', 'City', 'Profession', 'Dietary Habits', 'Degree',
            'Have you ever had suicidal thoughts ?',
            'Family History of Mental Illness'
        ]
        nominal_cols = [c for c in nominal_cols if c in df.columns]
        df = pd.get_dummies(df, columns=nominal_cols, drop_first=True)
        
        # Add missing columns
        for col in feature_columns:
            if col not in df:
                df[col] = 0
        
        df = df[feature_columns]
        processed_final = df.to_dict('records')[0]
        
        return jsonify({
            "success": True,
            "original_input": original,
            "after_numeric_processing": processed_before_encoding,
            "final_features": processed_final,
            "total_features": len(feature_columns)
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        X = preprocess_input(data)
        pred = model.predict(X)[0]
        proba = model.predict_proba(X)[0]

        return jsonify({
            "success": True,
            "prediction": int(pred),
            "label": "Depresi" if pred == 1 else "Tidak Depresi",
            "confidence": float(max(proba)),
            "probability": {
                "tidak_depresi": float(proba[0]),
                "depresi": float(proba[1])
            }
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
