
import numpy as np
import pandas as pd

np.random.seed(42)

n = 2000

data = pd.DataFrame({
    "date": pd.date_range("2024-01-01", periods=n, freq="D"),
    "marketing_spend": np.random.randint(100, 5000, n),
    "website_visits": np.random.randint(500, 10000, n),
    "customers": np.random.randint(50, 1000, n),
    "average_order_value": np.random.uniform(20, 300, n),
    "discount_rate": np.random.uniform(0, 0.4, n)
})

data["revenue"] = (
    data["customers"] * data["average_order_value"]
    * (1 - data["discount_rate"])
    + data["marketing_spend"] * 2
    + np.random.normal(0, 1000, n)
).clip(lower=0)

data["churn_risk"] = (
    (data["website_visits"] < 2000)
    & (data["discount_rate"] > 0.25)
).astype(int)

data.to_csv("data/business_data.csv", index=False)

print("Dataset created successfully!")
print(data.head())
print("Dataset shape:", data.shape)
