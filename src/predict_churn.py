
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "churn_model.pkl")


def predict_churn(
    marketing_spend,
    website_visits,
    customers,
    average_order_value,
    discount_rate
):
    customer_data = pd.DataFrame([{
        "marketing_spend": marketing_spend,
        "website_visits": website_visits,
        "customers": customers,
        "average_order_value": average_order_value,
        "discount_rate": discount_rate
    }])

    prediction = int(model.predict(customer_data)[0])
    probability = float(model.predict_proba(customer_data)[0][1])

    return {
        "churn_prediction": "High Risk" if prediction == 1 else "Low Risk",
        "churn_probability": round(probability * 100, 2)
    }


if __name__ == "__main__":
    result = predict_churn(3000, 5000, 400, 150, 0.10)
    print(result)
