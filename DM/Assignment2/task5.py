import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.neighbors import NearestNeighbors
from scipy.spatial import distance
import matplotlib.pyplot as plt

#load
df = pd.read_csv("housing.csv", header=None)

data = df.values
X = data[:, :-1]   # input features (13-dimensional)
y = data[:, -1]    # target

print("Original shape:", X.shape)

# dimensions redution
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print("Shape after PCA:", X_pca.shape)

#k-NN outlier detection
knn = 2
nbrs = NearestNeighbors(n_neighbors=knn, metric=distance.euclidean).fit(X_pca)
distances, indices = nbrs.kneighbors(X_pca)

outlier_score = distances[:, knn - 1]

#scatter
plt.figure(figsize=(10,6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=outlier_score, cmap='jet')
plt.colorbar(label="Outlier Score")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA (2D) + k-NN Outlier Detection (k=2)")
plt.show()
