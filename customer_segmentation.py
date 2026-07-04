import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("Dataset/customers.csv")

# Select features for clustering
X = df[['AnnualIncome', 'SpendingScore']]

# Elbow Method
wcss = []

for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(6,4))
plt.plot(range(1,11), wcss, marker='o')
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.grid(True)

plt.savefig("Images/elbow_method.png")
plt.show()

# Create KMeans Model
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)

# Predict clusters
df['Cluster'] = kmeans.fit_predict(X)

# Save updated dataset
df.to_csv("Dataset/customer_segments.csv", index=False)

# Plot Clusters
plt.figure(figsize=(8,6))

plt.scatter(
    df['AnnualIncome'],
    df['SpendingScore'],
    c=df['Cluster']
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")

plt.savefig("Images/customer_clusters.png")
plt.show()

print(df.head())

print("\nProject Completed Successfully!")