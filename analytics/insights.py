import pandas as pd

df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)

def generate_insights():

    best_region = (
        df.groupby("Region")["Sales"]
        .sum()
        .idxmax()
    )

    best_category = (
        df.groupby("Category")["Profit"]
        .sum()
        .idxmax()
    )

    top_customer = (
        df.groupby("Customer Name")["Sales"]
        .sum()
        .idxmax()
    )

    total_sales = round(
        df["Sales"].sum(),
        2
    )

    insights = [
        f"Best Sales Region: {best_region}",
        f"Most Profitable Category: {best_category}",
        f"Top Customer: {top_customer}",
        f"Total Revenue Generated: ₹{total_sales:,.0f}"
    ]

    return insights