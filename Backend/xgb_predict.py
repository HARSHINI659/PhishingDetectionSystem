import numpy as np
import pickle
import warnings
from manual_features import extract_features
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import load_model, Model

warnings.filterwarnings("ignore", category=UserWarning)

# -----------------------------
# Load XGBoost model
# -----------------------------
try:
    print("🔹 Loading trained XGBoost model...")
    with open("xgboost_model.pkl", "rb") as f:
        xgb_model = pickle.load(f)
except Exception as e:
    print("❌ Could not load XGBoost model:", e)
    exit()

# -----------------------------
# Load CNN feature extractor
# -----------------------------
try:
    print("🔹 Loading CNN feature extractor...")
    cnn_model = load_model("stacked_cnn_model.keras")
    feature_extractor = Model(inputs=cnn_model.input, outputs=cnn_model.layers[-2].output)
except Exception as e:
    print("❌ Could not load CNN model:", e)
    exit()

# -----------------------------
# Load tokenizer
# -----------------------------
try:
    print("🔹 Loading tokenizer...")
    with open("tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)
except Exception as e:
    print("❌ Could not load tokenizer:", e)
    exit()

MAX_LEN = 200

# -----------------------------
# Encode URLs for CNN
# -----------------------------
def encode_urls(urls):
    urls = [u.lower().strip() for u in urls]
    seq = tokenizer.texts_to_sequences(urls)
    return pad_sequences(seq, maxlen=MAX_LEN, padding='post', truncating='post')

# -----------------------------
# Extract combined features
# -----------------------------
def get_combined_features(urls):
    urls = [u.strip() for u in urls]
    X_manual = extract_features(urls)          # Manual numeric features
    X_seq = encode_urls(urls)
    X_cnn = feature_extractor.predict(X_seq, verbose=0)
    return np.hstack([X_cnn, X_manual])

# -----------------------------
# Predict a single URL
# -----------------------------
def predict_url(url):
    X_combined = get_combined_features([url])
    y_prob = xgb_model.predict_proba(X_combined)[0, 1]  # probability for class 1
    y_label = 1 if y_prob > 0.6 else 0                 # class prediction

    # Correct label mapping based on training
    label_map = {0: "Legitimate", 1: "Phishing"}
    print("\n🔹 URL:", url)
    print("Prediction:", label_map[y_label])
    print(f"Confidence: {y_prob*100:.2f}%")

# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    url = input("Enter a URL to check:\n").strip()
    if url:
        predict_url(url)
    else:
        print("⚠️ No URL entered.")
