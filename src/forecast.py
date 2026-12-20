
import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "revenue_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_revenue(
    marketing_spend,
    website_visits,
    customers,
    average_order_value,
    discount_rate
):
    input_data = pd.DataFrame([{
        "marketing_spend": marketing_spend,
        "website_visits": website_visits,
        "customers": customers,
        "average_order_value": average_order_value,
        "discount_rate": discount_rate
    }])

    prediction = model.predict(input_data)[0]

    return float(prediction)


if __name__ == "__main__":
    result = predict_revenue(
        marketing_spend=3000,
        website_visits=5000,
        customers=400,
        average_order_value=150,
        discount_rate=0.10
    )

    print("Predicted Revenue: $", round(result, 2))
