import pandas as pd

df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)

def generate_advanced_insights():

    best_region = (
        df.groupby("Region")["Sales"]
        .sum()
        .idxmax()
    )

    worst_region = (
        df.groupby("Region")["Sales"]
        .sum()
        .idxmin()
    )

    best_category = (
        df.groupby("Category")["Profit"]
        .sum()
        .idxmax()
    )

    worst_category = (
        df.groupby("Category")["Profit"]
        .sum()
        .idxmin()
    )

    avg_margin = round(
        df["Profit Margin"].mean(),
        2
    )

    insights = [

        f"Best Region: {best_region}",

        f"Worst Region: {worst_region}",

        f"Most Profitable Category: {best_category}",

        f"Least Profitable Category: {worst_category}",

        f"Average Profit Margin: {avg_margin}%",

        "Recommendation: Increase focus on high-profit categories.",

        "Recommendation: Review discount strategy in low-profit areas."
    ]

    return insights