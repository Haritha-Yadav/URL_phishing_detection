import os
import joblib
import pandas as pd
from urllib.parse import urlparse
from scipy.sparse import hstack

# =============================
# Load Model + Vectorizer
# =============================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = r"C:\Users\dhara\OneDrive\Desktop\URL\phishing_model.pkl"
vectorizer_path = os.path.join(BASE_DIR, "vectorizer.pkl")

model = joblib.load(model_path)
vectorizer = joblib.load( r"C:\Users\dhara\OneDrive\Desktop\URL\vectorizer.pkl")


# =============================
# Manual Feature Extraction
# (MUST MATCH TRAINING EXACTLY)
# =============================

def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc

    return [
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('@'),
        sum(c.isdigit() for c in url),
        1 if parsed.scheme == "https" else 0,
        len(domain)
    ]


# =============================
# Prediction Function
# =============================

def predict_url(url):

    # TF-IDF
    X_text = vectorizer.transform([url])

    # Manual features
    X_manual = pd.DataFrame([extract_features(url)])

    # Combine
    X = hstack([X_text, X_manual])

    # Predict
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0]

    confidence = round(max(probability) * 100, 2)

    if prediction == 1:
        result = "Phishing"
    else:
        result = "Legitimate"

    # Simple reasoning
    reasons = []

    if url.count('@') > 0:
        reasons.append("Contains '@' symbol")
    if url.count('-') > 2:
        reasons.append("Too many hyphens")
    if sum(c.isdigit() for c in url) > 5:
        reasons.append("Too many digits in URL")
    if not url.startswith("https"):
        reasons.append("Does not use HTTPS")

    if not reasons:
        reasons.append("URL structure looks safe")

    return result, reasons, confidence