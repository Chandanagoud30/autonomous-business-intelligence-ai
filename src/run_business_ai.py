import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.forecast import predict_revenue
from agents.business_agent import business_agent

predicted = predict_revenue(
    marketing_spend=3000,
    website_visits=5000,
    customers=400,
    average_order_value=150,
    discount_rate=0.10
)

result = business_agent.invoke({
    "revenue": 50000,
    "predicted_revenue": predicted,
    "analysis": "",
    "recommendation": ""
})

print("Predicted Revenue:", round(predicted, 2))
print("Business Analysis:", result["analysis"])
print("AI Recommendation:", result["recommendation"])