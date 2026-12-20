
from src.forecast import predict_revenue
from src.predict_churn import predict_churn


def test_revenue_prediction():
    result = predict_revenue(
        marketing_spend=3000,
        website_visits=5000,
        customers=400,
        average_order_value=150,
        discount_rate=0.10
    )

    assert isinstance(result, float)
    assert result >= 0


def test_customer_churn_prediction():
    result = predict_churn(
        marketing_spend=3000,
        website_visits=5000,
        customers=400,
        average_order_value=150,
        discount_rate=0.10
    )

    assert result["churn_prediction"] in ["High Risk", "Low Risk"]
    assert 0 <= result["churn_probability"] <= 100
