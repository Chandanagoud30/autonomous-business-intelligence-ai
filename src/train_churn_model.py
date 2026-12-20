
import pandas as pd
import joblib
from pathlib import Path
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

BASE_DIR = Path(__file__).resolve().parent.parent

data = pd.read_csv(BASE_DIR / "data" / "business_data.csv")

features = [
    "marketing_spend",
    "website_visits",
    "customers",
    "average_order_value",
    "discount_rate"
]

X = data[features]
y = data["churn_risk"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = XGBClassifier(
    n_estimators=100,
    max_depth=4,
    learning_rate=0.1,
    random_state=42,
    eval_metric="logloss"
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Customer Churn Model Results")
print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
print(classification_report(y_test, predictions, zero_division=0))

joblib.dump(model, BASE_DIR / "models" / "churn_model.pkl")

print("Churn model saved successfully!")
