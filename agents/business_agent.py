
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class BusinessState(TypedDict):
    revenue: float
    predicted_revenue: float
    analysis: str
    recommendation: str

def analyze_business(state: BusinessState):
    actual = state["revenue"]
    predicted = state["predicted_revenue"]

    difference = predicted - actual

    if difference > 10000:
        analysis = "Revenue is expected to increase significantly."
        recommendation = "Prepare inventory and increase marketing carefully."
    elif difference < -10000:
        analysis = "Revenue may decrease significantly."
        recommendation = "Review expenses and investigate customer demand."
    else:
        analysis = "Revenue is expected to remain relatively stable."
        recommendation = "Continue monitoring business performance."

    return {
        "analysis": analysis,
        "recommendation": recommendation
    }

workflow = StateGraph(BusinessState)
workflow.add_node("analyze", analyze_business)

workflow.add_edge(START, "analyze")
workflow.add_edge("analyze", END)

business_agent = workflow.compile()
