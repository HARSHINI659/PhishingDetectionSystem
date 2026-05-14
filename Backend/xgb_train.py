import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle
import warnings
import logging

# Ignore warnings and unnecessary logs
warnings.filterwarnings("ignore", category=UserWarning)
logging.getLogger("xgboost").setLevel(logging.ERROR)

print("🔹 Loading dataset...")
X_train_combined = np.load('X_train_combined.npy')
X_test_combined = np.load('X_test_combined.npy')
y_train = np.load('y_train.npy')
y_test = np.load('y_test.npy')

# Combine train and test for final training
X = np.concatenate((X_train_combined, X_test_combined))
y = np.concatenate((y_train, y_test))

print(f"✅ Dataset shape: {X.shape}, Labels: {y.shape}")

# Split again into training and validation
X_train, X_valid, y_train, y_valid = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 🔹 Load best parameters from Optuna tuning
with open("best_params.pkl", "rb") as f:
    best_params = pickle.load(f)

print("🎯 Loaded Optuna best parameters:")
for k, v in best_params.items():
    print(f"   {k}: {v}")

# Initialize model with best parameters
model = xgb.XGBClassifier(
    **best_params,
    use_label_encoder=False,
    random_state=42,
    verbosity=0
)

print("🚀 Training XGBoost model with Optuna best params...")
model.fit(X_train, y_train)

# Evaluate accuracy
y_pred = model.predict(X_valid)
accuracy = accuracy_score(y_valid, y_pred)
print(f"✅ Validation Accuracy (Optuna Tuned): {accuracy:.4f}")

# Save trained model
with open("xgboost_model.pkl", "wb") as f:
    pickle.dump(model, f)
print("💾 Model saved as 'xgboost_model.pkl'")
