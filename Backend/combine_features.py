# combine_feature.py
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from manual_features import extract_features # safe manual feature extractor

# -----------------------------
# 1️⃣ Load dataset
# -----------------------------
print("🔹 Loading dataset...")
df = pd.read_csv("combined_dataset_new.csv")
df = df[['url', 'label']].dropna()
df['url'] = df['url'].astype(str)
df['label'] = df['label'].astype(int)

X = df['url']
y = df['label']

# -----------------------------
# 2️⃣ Train-test split
# -----------------------------
print("🔹 Splitting dataset...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# -----------------------------
# 3️⃣ Load CNN features
# -----------------------------
print("🔹 Loading CNN features...")
X_train_cnn = np.load("X_train_cnn.npy")
X_test_cnn = np.load("X_test_cnn.npy")

print("Shapes: X_train_cnn:", X_train_cnn.shape, "X_test_cnn:", X_test_cnn.shape)

# -----------------------------
# 4️⃣ Extract manual features safely
# -----------------------------
print("🔹 Extracting manual features (train)...")
X_train_manual = extract_features(X_train)

print("🔹 Extracting manual features (test)...")
X_test_manual = extract_features(X_test)

print("Shapes: X_train_manual:", X_train_manual.shape, "X_test_manual:", X_test_manual.shape)

# -----------------------------
# 5️⃣ Combine CNN + manual features
# -----------------------------
print("🔹 Combining features...")
X_train_combined = np.hstack([X_train_cnn, X_train_manual])
X_test_combined = np.hstack([X_test_cnn, X_test_manual])

print("Shapes: X_train_combined:", X_train_combined.shape, "X_test_combined:", X_test_combined.shape)

# -----------------------------
# 6️⃣ Save combined features and labels
# -----------------------------
np.save("X_train_combined.npy", X_train_combined)
np.save("X_test_combined.npy", X_test_combined)
np.save("y_train.npy", y_train)
np.save("y_test.npy", y_test)

print("✅ Combined features saved successfully!")
