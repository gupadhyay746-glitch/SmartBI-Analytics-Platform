import pandas as pd

customer_df = pd.read_csv(
    "datasets/customer_segments.csv"
)

def get_customer_summary():

    counts = (
        customer_df["Segment"]
        .value_counts()
        .to_dict()
    )

    premium = counts.get("Premium", 0)
    regular = counts.get("Regular", 0)
    low_value = counts.get("Low Value", 0)

    top_customers = (
        customer_df
        .sort_values(
            by="Sales",
            ascending=False
        )
        .head(10)
        [
            [
                "Customer ID",
                "Sales",
                "Profit"
            ]
        ]
    )

    return {
        "premium": premium,
        "regular": regular,
        "low_value": low_value,
        "top_customers": top_customers.to_dict(
            orient="records"
        )
    }