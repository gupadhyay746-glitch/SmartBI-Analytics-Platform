import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    r2_score
)

import os


os.makedirs(
    "reports/forecasting",
    exist_ok=True
)


df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)

df["Order Date"] = pd.to_datetime(
    df["Order Date"]
)


monthly_sales = (
    df.groupby(
        pd.Grouper(
            key="Order Date",
            freq="ME"
        )
    )["Sales"]
    .sum()
    .reset_index()
)

print(monthly_sales.head())


monthly_sales["Month_Index"] = range(
    len(monthly_sales)
)


X = monthly_sales[
    ["Month_Index"]
]

y = monthly_sales[
    "Sales"
]


model = LinearRegression()

model.fit(X, y)


monthly_sales["Predicted"] = (
    model.predict(X)
)


mae = mean_absolute_error(
    y,
    monthly_sales["Predicted"]
)

r2 = r2_score(
    y,
    monthly_sales["Predicted"]
)

print("MAE:", mae)
print("R2:", r2)



last_index = (
    monthly_sales["Month_Index"]
    .max()
)


future_indexes = pd.DataFrame({
    "Month_Index":
    range(
        last_index + 1,
        last_index + 7
    )
})


future_sales = model.predict(
    future_indexes
)


print("\nNext 6 Month Forecast")

for i, value in enumerate(
    future_sales,
    start=1
):
    print(
        f"Month {i}: {value:.2f}"
    )



plt.figure(figsize=(12,6))

plt.plot(
    monthly_sales["Month_Index"],
    monthly_sales["Sales"],
    label="Actual Sales"
)

plt.plot(
    monthly_sales["Month_Index"],
    monthly_sales["Predicted"],
    label="Predicted Sales"
)

plt.legend()

plt.title(
    "Sales Forecasting"
)

plt.xlabel(
    "Month Index"
)

plt.ylabel(
    "Sales"
)

plt.savefig(
    "reports/forecasting/sales_forecast.png"
)

plt.close()


forecast_df = pd.DataFrame({
    "Future_Month":
    range(1,7),

    "Forecasted_Sales":
    future_sales
})

forecast_df.to_csv(
    "datasets/sales_forecast.csv",
    index=False
)



print("\nForecasting Completed")


