import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from agents.business_agent import business_agent

result = business_agent.invoke({
    "revenue": 50000,
    "predicted_revenue": 75000,
    "analysis": "",
    "recommendation": ""
})

print("Business Analysis:", result["analysis"])
print("AI Recommendation:", result["recommendation"])