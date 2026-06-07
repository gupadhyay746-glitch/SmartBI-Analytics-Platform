import pandas as pd

df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)

def get_kpis():

    total_sales = round(
        df["Sales"].sum(),
        2
    )

    total_profit = round(
        df["Profit"].sum(),
        2
    )

    total_orders = len(df)

    total_customers = (
        df["Customer ID"]
        .nunique()
    )

    return {
        "sales": total_sales,
        "profit": total_profit,
        "orders": total_orders,
        "customers": total_customers
    }