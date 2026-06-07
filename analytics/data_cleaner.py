import pandas as pd


def clean_data():

    print("Loading Dataset...")

    df = pd.read_csv("datasets/superstore.csv")

    # -----------------------------
    # Convert Date Columns
    # -----------------------------

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    # -----------------------------
    # Remove Duplicates
    # -----------------------------

    df = df.drop_duplicates()

    # -----------------------------
    # Feature Engineering
    # -----------------------------

    # Year
    df["Year"] = df["Order Date"].dt.year

    # Month Number
    df["Month"] = df["Order Date"].dt.month

    # Month Name
    df["Month Name"] = df["Order Date"].dt.month_name()

    # Quarter
    df["Quarter"] = df["Order Date"].dt.quarter

    # Day Name
    df["Day Name"] = df["Order Date"].dt.day_name()

    # Profit Margin %
    df["Profit Margin"] = (
        df["Profit"] / df["Sales"]
    ) * 100

    # Shipping Time
    df["Processing Days"] = (
        df["Ship Date"] - df["Order Date"]
    ).dt.days

    # -----------------------------
    # Save Clean Dataset
    # -----------------------------

    df.to_csv(
        "datasets/cleaned_superstore.csv",
        index=False
    )

    print("\nDataset Cleaned Successfully")

    print("\nNew Shape:")
    print(df.shape)

    print("\nNew Columns:")
    print(df.columns)

    return df


if __name__ == "__main__":
    clean_data()