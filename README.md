<<<<<<< HEAD
# Autonomous Business Intelligence & AI Agent

An end-to-end Business Intelligence application combining Machine Learning, predictive analytics, and a LangGraph-based workflow to forecast revenue, estimate customer churn risk, and provide business recommendations.

## Project Overview

This project helps businesses understand performance using machine learning models and an interactive dashboard. Users can enter business metrics and receive revenue predictions, customer churn estimates, and business recommendations.

## Key Features

- Revenue forecasting using Random Forest Regression.
- Customer churn prediction using XGBoost.
- Business analysis workflow using LangGraph.
- Business recommendations based on revenue predictions.
- Interactive Streamlit dashboard.
- FastAPI backend with REST API endpoints.
- Revenue charts and business KPI visualization.
- Prediction history and CSV report download.
- Automated tests using Pytest.

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- XGBoost
- LangGraph
- FastAPI
- Streamlit
- Plotly
- Joblib
- Pytest

## Project Architecture

1. Enter business metrics in the Streamlit dashboard.
2. Send the data to the FastAPI backend.
3. Predict revenue using the trained Random Forest model.
4. Estimate customer churn risk using the XGBoost model.
5. Analyze revenue performance using a LangGraph workflow.
6. Generate business recommendations.
7. Display results through the interactive dashboard.

## Project Structure

```text
autonomous-business-intelligence-ai/
├── agents/
│   └── business_agent.py
├── api/
│   └── main.py
├── dashboard/
│   └── app.py
├── data/
├── models/
├── reports/
├── screenshots/
│   ├── dashboard-overview.png
│   └── revenue-churn.png
├── src/
│   ├── generate_data.py
│   ├── train_model.py
│   ├── forecast.py
│   ├── train_churn_model.py
│   ├── predict_churn.py
│   ├── test_agent.py
│   └── run_business_ai.py
├── tests/
│   └── test_models.py
├── requirements.txt
└── README.md
```

## Model Performance

### Revenue Prediction – Random Forest

- MAE: 3,579.62
- RMSE: 5,039.24
- R² Score: 0.9909

### Customer Churn Prediction – XGBoost

- Test accuracy: 100%
- Test samples: 400

**Note:** These results are based on synthetic data. Revenue values are generated using defined relationships, and churn labels are rule-generated from input features. These metrics are for prototype demonstration and do not represent validated real-world performance.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Chandanagoud30/autonomous-business-intelligence-ai.git
cd autonomous-business-intelligence-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate data and train models

```bash
python -m src.generate_data
python -m src.train_model
python -m src.train_churn_model
```

### 5. Start the FastAPI backend

```bash
python -m uvicorn api.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

### 6. Start the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
python -m streamlit run dashboard/app.py
```

Dashboard: http://localhost:8501

## API Endpoint

**POST `/analyze`**

Returns:

- Predicted revenue
- Business performance analysis
- Business recommendation
- Customer churn prediction and probability

## Run Tests

```bash
python -m pytest -v
```

## Project Screenshots

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### Revenue and Churn Analytics

![Revenue and Churn Analytics](screenshots/revenue-churn.png)

## Future Improvements

- Integrate a large language model for natural-language business insights.
- Use real-world business datasets.
- Improve model validation.
- Add natural-language business question answering.
- Deploy the application to a cloud platform.

## Disclaimer

This is an educational prototype built using synthetic data. Its predictions and recommendations should not be used as the sole basis for real business decisions.

## Author

**Chandana Gurram**

GitHub: https://github.com/Chandanagoud30
## Project Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard.png)

### Customer Churn Analysis
![Customer Churn Analysis](screenshots/screenshotschurn-analysis.png.png)

### Revenue Chart
![Revenue Chart](screenshots/screenshotsrevenue-chart.png.png)
=======
# autonomous-business-intelligence-ai
Autonomous Business Intelligence application using Machine Learning, LangGraph, FastAPI and Streamlit.
>>>>>>> 22a0cc7ded4d3e2d67b6f60c41d4d73cc356e644
