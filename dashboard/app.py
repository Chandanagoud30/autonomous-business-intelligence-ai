
import streamlit as st
import requests
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="AI Business Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 Autonomous Business Intelligence")
st.caption("Predictive Machine Learning | Autonomous AI Agent | Business Analytics")

if "history" not in st.session_state:
    st.session_state.history = []

st.subheader("Business Input")

col1, col2 = st.columns(2)

with col1:
    marketing = st.number_input("Marketing Spend ($)", min_value=0.0, value=3000.0)
    visits = st.number_input("Website Visits", min_value=0, value=5000)
    customers = st.number_input("Customers", min_value=0, value=400)

with col2:
    order_value = st.number_input("Average Order Value ($)", min_value=0.0, value=150.0)
    discount = st.slider("Discount Rate", 0.0, 1.0, 0.10)
    current_revenue = st.number_input("Current Revenue ($)", min_value=0.0, value=50000.0)

if st.button("Analyze Business", type="primary"):

    payload = {
        "marketing_spend": marketing,
        "website_visits": visits,
        "customers": customers,
        "average_order_value": order_value,
        "discount_rate": discount,
        "current_revenue": current_revenue
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json=payload,
            timeout=30
        )

        response.raise_for_status()
        result = response.json()

        predicted = result["predicted_revenue"]
        churn = result["customer_churn"]

        st.session_state.history.append({
            "Current Revenue": current_revenue,
            "Predicted Revenue": predicted,
            "Churn Risk": churn["churn_prediction"],
            "Churn Probability": churn["churn_probability"]
        })

        st.success("Business analysis completed!")

        # Revenue KPIs
        st.subheader("Business Performance KPIs")

        k1, k2, k3 = st.columns(3)

        k1.metric("Current Revenue", f"${current_revenue:,.2f}")
        k2.metric("Predicted Revenue", f"${predicted:,.2f}")

        difference = predicted - current_revenue
        percentage = (
            difference / current_revenue * 100
            if current_revenue else 0
        )

        k3.metric(
            "Revenue Difference",
            f"${difference:,.2f}",
            delta=f"{percentage:.2f}%"
        )

        # Revenue chart
        st.subheader("Revenue Comparison")

        fig = go.Figure(data=[
            go.Bar(
                x=["Current Revenue", "Predicted Revenue"],
                y=[current_revenue, predicted],
                text=[f"${current_revenue:,.2f}", f"${predicted:,.2f}"],
                textposition="auto"
            )
        ])

        fig.update_layout(
            title="Current vs Predicted Revenue",
            yaxis_title="Revenue ($)",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Customer churn
        st.subheader("Customer Churn Analysis")

        c1, c2 = st.columns(2)

        c1.metric("Churn Risk", churn["churn_prediction"])
        c2.metric(
            "Churn Probability",
            f'{churn["churn_probability"]}%'
        )

        st.progress(
            min(churn["churn_probability"] / 100, 1.0),
            text="Customer Churn Probability"
        )

        # AI recommendations
        st.subheader("AI Business Insights")
        st.info(result["analysis"])
        st.success(result["recommendation"])

    except requests.exceptions.RequestException as error:
        st.error(f"API connection error: {error}")

# Prediction history
if st.session_state.history:

    st.subheader("Prediction History")

    history_df = pd.DataFrame(st.session_state.history)

    st.dataframe(history_df, use_container_width=True)

    csv = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Business Report",
        data=csv,
        file_name="business_report.csv",
        mime="text/csv"
    )
