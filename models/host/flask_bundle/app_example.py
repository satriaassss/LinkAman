# app_example.py - contoh minimal integrasi Flask untuk LinkAman
# Jalankan:  pip install flask scikit-learn joblib pandas tldextract  &&  python app_example.py
import json, os
import joblib
import pandas as pd
from flask import Flask, request, jsonify

import linkaman_features as lf          # modul fitur yang SAMA dengan saat training

HERE = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(HERE, "best_model.joblib"))
with open(os.path.join(HERE, "feature_columns.json")) as f:
    FEATURE_COLUMNS = json.load(f)
assert FEATURE_COLUMNS == lf.FEATURE_COLUMNS

app = Flask(__name__)


def predict_url(url):
    url = (url or "").strip()
    if "://" not in url:
        url = "http://" + url            # tanpa skema -> has_https = 0 (lihat model_card.json)
    if not lf.is_valid_url(url):
        return {"valid": False, "error": "URL tidak valid"}
    X = pd.DataFrame([lf.extract_features(url)], columns=FEATURE_COLUMNS)
    label = int(model.predict(X)[0])
    out = {"valid": True, "url": url, "label": label,
           "prediction": "phishing" if label == 1 else "legitimate"}
    if hasattr(model, "predict_proba"):
        out["phishing_probability"] = float(model.predict_proba(X)[0, 1])
    else:
        out["decision_score"] = float(model.decision_function(X)[0])
    return out


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    return jsonify(predict_url(data.get("url", "")))


if __name__ == "__main__":
    app.run(debug=True)
