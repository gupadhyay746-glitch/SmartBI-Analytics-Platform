# import pandas as pd

# def load_data():
#     df = pd.read_csv("datasets/superstore.csv")
#     return df

# if __name__ == "__main__":
#     df = load_data()

#     print(df.head())



import pandas as pd

df = pd.read_csv("datasets/superstore.csv")

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())