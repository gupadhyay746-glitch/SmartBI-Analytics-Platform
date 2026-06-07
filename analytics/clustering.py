import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

import os

os.makedirs(
    "reports/clustering",
    exist_ok=True
)


df = pd.read_csv(
    "datasets/cleaned_superstore.csv"
)



customer_df = (
    df.groupby("Customer ID")
      .agg({
          "Sales":"sum",
          "Profit":"sum",
          "Quantity":"sum"
      })
      .reset_index()
)


print(customer_df.head())


features = customer_df[
    ["Sales","Profit","Quantity"]
]


scaler = StandardScaler()

scaled_features = scaler.fit_transform(
    features
)

wcss = []

for k in range(1,11):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(scaled_features)

    wcss.append(model.inertia_)





plt.figure(figsize=(8,5))

plt.plot(
    range(1,11),
    wcss,
    marker="o"
)

plt.title("Elbow Method")

plt.xlabel("Number of Clusters")

plt.ylabel("WCSS")

plt.savefig(
    "reports/clustering/elbow_method.png"
)

plt.close()




kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

customer_df["Cluster"] = (
    kmeans.fit_predict(
        scaled_features
    )
)




print(
    customer_df["Cluster"]
    .value_counts()
)



print(
    customer_df.groupby("Cluster")
    [["Sales","Profit","Quantity"]]
    .mean()
)



cluster_summary = (
    customer_df.groupby("Cluster")
    ["Sales"]
    .mean()
    .sort_values()
)


cluster_map = {
    1: "Low Value",
    0: "Regular",
    2: "Premium"
}


customer_df["Segment"] = (
    customer_df["Cluster"]
    .map(cluster_map)
)


customer_df.to_csv(
    "datasets/customer_segments.csv",
    index=False
)


segment_counts = (
    customer_df["Segment"]
    .value_counts()
)

plt.figure(figsize=(8,5))

segment_counts.plot(
    kind="bar"
)

plt.title(
    "Customer Segments"
)

plt.ylabel(
    "Number of Customers"
)

plt.tight_layout()

plt.savefig(
    "reports/clustering/customer_segments.png"
)

plt.close()



plt.figure(figsize=(10,6))

sns.scatterplot(
    data=customer_df,
    x="Sales",
    y="Profit",
    hue="Segment"
)

plt.title(
    "Customer Segmentation"
)

plt.savefig(
    "reports/clustering/customer_segmentation_scatter.png"
)

plt.close()


print("Clustering completed.")

