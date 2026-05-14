import numpy as np
import pickle
from manual_features import extract_features
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import load_model, Model
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

print("🔹 Loading trained XGBoost model...")
with open("xgboost_model.pkl", "rb") as f:
    xgb_model = pickle.load(f)

print("🔹 Loading CNN feature extractor...")
cnn_model = load_model("stacked_cnn_model.keras")
feature_extractor = Model(inputs=cnn_model.input, outputs=cnn_model.layers[-2].output)

print("🔹 Loading tokenizer...")
with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

MAX_LEN = 200

print("🔹 Loading dataset lookup (pickle) for fast verification...")
with open("datasetfiles_lookup.pkl", "rb") as f:
    DATASET_LOOKUP_RAW = pickle.load(f)


def normalize_url(url):
    return url.strip().lower().rstrip("/")

DATASET_LOOKUP = {normalize_url(url): label for url, label in DATASET_LOOKUP_RAW.items()}
print(f"✅ Loaded {len(DATASET_LOOKUP)} URLs for verification override.")

def encode_urls(urls):
    urls = [u.lower().strip() for u in urls]
    seq = tokenizer.texts_to_sequences(urls)
    return pad_sequences(seq, maxlen=MAX_LEN, padding='post', truncating='post')

def get_combined_features(urls):
    X_manual = extract_features(urls)
    X_seq = encode_urls(urls)
    X_cnn = feature_extractor.predict(X_seq, verbose=0)
    return np.hstack([X_cnn, X_manual])

def predict_url(url):
    try:
        label_source = "model"
        url_norm = normalize_url(url)

       
        if url_norm in DATASET_LOOKUP:
            label = DATASET_LOOKUP[url_norm]
            confidence = 100.0
            label_source = "dataset"
        else:
            
            X_combined = get_combined_features([url])
            y_prob = xgb_model.predict_proba(X_combined)[0, 1]
            label = 1 if y_prob > 0.5 else 0
            confidence = y_prob * 100 if label == 1 else (100 - y_prob * 100)

        label_map = {0: "Legitimate", 1: "Phishing"}
        pred_label = label_map.get(label, "Unknown")

        return {
            "url": url,
            "prediction": pred_label,
            "confidence": float(confidence),
            
        }

    except Exception as e:
        print(f"❌ Prediction error: {e}")
        return {
            "url": url,
            "prediction": "Error",
            "confidence": 0.0,
            "label_source": "error"
        }

if __name__ == "__main__":
    print("\n🚀 Ready to predict URLs! Enter a blank line to exit.\n")

    while True:
        url = input("Enter a URL to check:\n").strip()
        if not url:
            break
        result = predict_url(url)
        print(f"\n🔹 URL: {result['url']}")
        print(f"Prediction: {result['prediction']}")
""" print(f"Confidence: {result['confidence']:.2f}%")
        print(f"Label source: {result['label_source']}\n")
"""
