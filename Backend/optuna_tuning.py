import optuna
import pickle
import numpy as np
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score

print("🔹 Loading dataset...")
X_train = np.load("X_train_combined.npy")
X_test = np.load("X_test_combined.npy")
y_train = np.load("y_train.npy")
y_test = np.load("y_test.npy")
print(f"✅ Dataset loaded. Shape: {X_train.shape}, Labels: {y_train.shape}")

print("🚀 Starting Optuna tuning for XGBoost...")

def objective(trial):
    params = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 500),
        'max_depth': trial.suggest_int('max_depth', 3, 15),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3),
        'subsample': trial.suggest_float('subsample', 0.5, 1.0),
        'colsample_bytree': trial.suggest_float('colsample_bytree', 0.5, 1.0),
        'gamma': trial.suggest_float('gamma', 0, 5),
        'reg_alpha': trial.suggest_float('reg_alpha', 1e-5, 5),
        'reg_lambda': trial.suggest_float('reg_lambda', 1e-5, 5),
        'objective': 'binary:logistic',  
        'eval_metric': 'logloss',        
    }

    
    model = XGBClassifier(**params)
    model.fit(X_train, y_train, verbose=False)
    
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    return acc
optuna.logging.set_verbosity(optuna.logging.CRITICAL)

study = optuna.create_study(direction='maximize')
study.optimize(objective, n_trials=50, show_progress_bar=False)

best_params = study.best_params
print("✅ Best Parameters Found:")
for k, v in best_params.items():
    print(f"   {k}: {v}")

with open("best_params.pkl", "wb") as f:
    pickle.dump(best_params, f)

print("🎯 Best parameters saved to best_params.pkl")
