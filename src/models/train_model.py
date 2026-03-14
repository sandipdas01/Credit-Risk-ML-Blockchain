from ucimlrepo import fetch_ucirepo
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib, os

# 1. Load UCI dataset
print("⏳ Loading UCI Credit Card Default dataset...")
dataset = fetch_ucirepo(id=350)
X = dataset.data.features
y = dataset.data.targets
print(f"✅ Loaded: {X.shape[0]} rows | Columns: {list(X.columns)}")

# 2. Select features (X1-X23 numbered format)
FEATURES = ['X1', 'X5', 'X6', 'X7', 'X12', 'X18', 'X19']
TARGET = 'Y'

X_sel = X[FEATURES]
y_sel = y[TARGET]

print(f"✅ Default rate: {y_sel.mean():.1%}")

# 3. Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X_sel, y_sel, test_size=0.2, random_state=42, stratify=y_sel
)

# 4. Train XGBoost
print("⏳ Training XGBoost model...")
model = XGBClassifier(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.05,
    scale_pos_weight=3,
    eval_metric='logloss',
    random_state=42
)
model.fit(X_train, y_train)

# 5. Evaluate
print("\n📊 Model Performance:")
print(classification_report(y_test, model.predict(X_test)))

# 6. Save
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/xgboost_model.pkl')
joblib.dump(FEATURES, 'models/feature_names.pkl')
print("✅ Model saved  → models/xgboost_model.pkl")
print("✅ Features saved → models/feature_names.pkl")
