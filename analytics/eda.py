import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os




plt.style.use("ggplot")

df = pd.read_csv("datasets/cleaned_superstore.csv")


os.makedirs("reports/charts", exist_ok=True)



##  data overview

def dataset_overview():

    print("\n========== DATASET OVERVIEW ==========")

    print("Shape:", df.shape)

    print("\nColumns:")

    for col in df.columns:
        print(col)


## sales by category
def sales_by_category():

    plt.figure(figsize=(8,5))

    sales = df.groupby("Category")["Sales"].sum()

    sales.plot(kind="bar")

    plt.title("Sales by Category")

    plt.ylabel("Sales")

    plt.tight_layout()

    plt.savefig(
        "reports/charts/sales_by_category.png"
    )

    plt.close()


## profit by category

def profit_by_category():

    plt.figure(figsize=(8,5))

    profit = df.groupby("Category")["Profit"].sum()

    profit.plot(kind="bar")

    plt.title("Profit by Category")

    plt.ylabel("Profit")

    plt.tight_layout()

    plt.savefig(
        "reports/charts/profit_by_category.png"
    )

    plt.close()


## sales by region 
def sales_by_region():

    plt.figure(figsize=(8,5))

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .sort_values()
    )

    region_sales.plot(kind="barh")

    plt.title("Sales by Region")

    plt.tight_layout()

    plt.savefig(
        "reports/charts/sales_by_region.png"
    )

    plt.close()

## monthly sales trend

def monthly_sales_trend():

    monthly_sales = (
        df.groupby("Month")["Sales"]
        .sum()
    )

    plt.figure(figsize=(10,5))

    plt.plot(
        monthly_sales.index,
        monthly_sales.values,
        marker="o"
    )

    plt.title("Monthly Sales Trend")

    plt.xlabel("Month")

    plt.ylabel("Sales")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "reports/charts/monthly_sales_trend.png"
    )

    plt.close()



## coorelation heatmap

def correlation_heatmap():

    numeric_cols = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Profit Margin",
        "Processing Days"
    ]

    plt.figure(figsize=(8,6))

    sns.heatmap(
        df[numeric_cols].corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()

    plt.savefig(
        "reports/charts/correlation_heatmap.png"
    )

    plt.close()




## top 10 customer sales

def top_customers():

    customers = (
        df.groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10,5))

    customers.plot(kind="bar")

    plt.title("Top 10 Customers")

    plt.ylabel("Sales")

    plt.tight_layout()

    plt.savefig(
        "reports/charts/top_customers.png"
    )

    plt.close()





if __name__ == "__main__":

    dataset_overview()

    sales_by_category()

    profit_by_category()

    sales_by_region()

    monthly_sales_trend()

    correlation_heatmap()

    top_customers()

    print("\nEDA Completed Successfully")

