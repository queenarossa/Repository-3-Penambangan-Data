import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Preprocessing
df_clean = df.drop(columns=["CustomerID"])
df_clean["Gender"] = df_clean["Gender"].map({"Male": 0, "Female": 1})

# Standarisasi
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_clean)

# K-Means
kmeans = KMeans(n_clusters=3, random_state=42)
labels = kmeans.fit_predict(X_scaled)

df["Cluster"] = labels

# Evaluasi
score = silhouette_score(X_scaled, labels)
print("Silhouette Score:", score)

# PCA untuk visualisasi
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

plt.figure()
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=labels)
plt.xlabel("PCA 1")
plt.ylabel("PCA 2")
plt.title("Hasil Klastering K-Means")
plt.show()
