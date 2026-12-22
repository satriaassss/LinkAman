import joblib, json, pandas as pd
import linkaman_features as lf

model = joblib.load("best_model.joblib")
cols = json.load(open("feature_columns.json"))
card = json.load(open("model_card.json"))
print("model:", card.get("best_model"), "| set fitur:", card.get("feature_set"), "| jumlah fitur:", len(cols))

urls = [
    "https://www.google.com",
    "https://google.com",
    "https://drive.google.com",
    "https://www.wikipedia.org",
    "https://en.wikipedia.org",
    "https://github.com",
    "https://web.telegram.org",
    "http://secure-login.account-verify.example.xyz",
    "http://192.168.0.1",
]
for u in urls:
    X = pd.DataFrame([lf.extract_features(u)], columns=cols)
    p = model.predict_proba(X)[0][list(model.classes_).index(1)]
    print(f"{p:.4f}  {u}")