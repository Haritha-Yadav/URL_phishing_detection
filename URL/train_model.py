import pandas as pd
import re
import joblib
from urllib.parse import urlparse
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# =========================
# 1️⃣ Load Dataset
# =========================
df = pd.read_csv("phishing.csv")   # must contain columns: url , label


# =========================
# 2️⃣ Extra Feature Engineering
# =========================
def extract_features(url):import os
import re
import joblib
import pandas as pd
from urllib.parse import urlparse

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from scipy.sparse import hstack


# =====================================================
# 1️⃣ Load Dataset
# =====================================================

DATA_PATH = "phishing.csv"  # make sure this file exists

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError("phishing.csv not found in project directory")

df = pd.read_csv(DATA_PATH)

if "url" not in df.columns or "label" not in df.columns:
    raise ValueError("Dataset must contain 'url' and 'label' columns")

print("Dataset Loaded Successfully")
print("Total Samples:", len(df))


# =====================================================
# 2️⃣ Manual Feature Engineering
# =====================================================

def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc

    features = {
        "url_length": len(url),
        "dot_count": url.count('.'),
        "hyphen_count": url.count('-'),
        "at_symbol_count": url.count('@'),
        "digit_count": sum(c.isdigit() for c in url),
        "has_https": 1 if parsed.scheme == "https" else 0,
        "domain_length": len(domain),
    }

    return list(features.values())


# Apply manual feature extraction
X_manual = df['url'].apply(extract_features)
X_manual = pd.DataFrame(X_manual.tolist())

print("Manual Features Extracted")


# =====================================================
# 3️⃣ TF-IDF Feature Extraction (Character Level)
# =====================================================

vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(2, 4),
    max_features=5000
)

X_text = vectorizer.fit_transform(df['url'])

print("TF-IDF Features Extracted")


# =====================================================
# 4️⃣ Combine Features
# =====================================================

X = hstack([X_text, X_manual])
y = df['label']

print("Features Combined")
print("Total Feature Count:", X.shape[1])


# =====================================================
# 5️⃣ Train-Test Split
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Train-Test Split Done")


# =====================================================
# 6️⃣ Train Model
# =====================================================

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=None,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model Training Completed")


# =====================================================
# 7️⃣ Evaluate Model
# =====================================================

pred = model.predict(X_test)

accuracy = accuracy_score(y_test, pred)
print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, pred))


# =====================================================
# 8️⃣ Save Model & Vectorizer
# =====================================================

joblib.dump(model, "phishing_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel and Vectorizer Saved Successfully!")
print("Files created:")
print(" - phishing_model.pkl")
print(" - vectorizer.pkl")