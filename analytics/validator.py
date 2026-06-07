import pandas as pd

df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)

print(df.head())

print("\nColumns:")
print(df.columns)

print("\nShape:")
print(df.shape)