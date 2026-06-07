import pandas as pd

forecast_df = pd.read_csv(
    "datasets/sales_forecast.csv"
)

def get_forecast_data():

    return forecast_df.to_dict(
        orient="records"
    )