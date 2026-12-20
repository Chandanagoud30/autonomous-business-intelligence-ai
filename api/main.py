
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from pydantic import BaseModel
from src.forecast import predict_revenue
from src.predict_churn import predict_churn
from agents.business_agent import business_agent

app = FastAPI(title="Autonomous Business Intelligence API")

class BusinessInput(BaseModel):
    marketing_spend: float
    website_visits: int
    customers: int
    average_order_value: float
    discount_rate: float
    current_revenue: float

@app.get("/")
def home():
    return {"message": "Business Intelligence AI API is running"}

@app.post("/analyze")
def analyze_business(data: BusinessInput):

    predicted = predict_revenue(
        data.marketing_spend,
        data.website_visits,
        data.customers,
        data.average_order_value,
        data.discount_rate
    )

    churn_result = predict_churn(
        data.marketing_spend,
        data.website_visits,
        data.customers,
        data.average_order_value,
        data.discount_rate
    )

    result = business_agent.invoke({
        "revenue": data.current_revenue,
        "predicted_revenue": predicted,
        "analysis": "",
        "recommendation": ""
    })

    return {
        "predicted_revenue": round(predicted, 2),
        "analysis": result["analysis"],
        "recommendation": result["recommendation"],
        "customer_churn": churn_result
    }
