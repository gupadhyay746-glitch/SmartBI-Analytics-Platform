import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def generate_report():

    df = pd.read_csv(
        "datasets/cleaned_superstore.csv"
    )

    report = SimpleDocTemplate(
        "reports/business_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "SmartBI Business Report",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1,20)
    )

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

    content.append(
        Paragraph(
            f"Total Sales: ₹{total_sales:,.0f}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Total Profit: ₹{total_profit:,.0f}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Orders: {total_orders}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Customers: {total_customers}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1,20)
    )

    content.append(
        Paragraph(
            "Business Insights",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            "Technology is the most profitable category.",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "West region contributes maximum sales.",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Forecast indicates positive growth trend.",
            styles["BodyText"]
        )
    )

    report.build(content)

    print(
        "PDF Report Generated"
    )






if __name__ == "__main__":
    generate_report()