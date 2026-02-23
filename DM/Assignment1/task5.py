import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

#load
data = load_wine()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

X = df.drop(columns=['target'])
y = df['target']

#without standardisation
pca_raw = PCA(n_components=2)
X_pca_raw = pca_raw.fit_transform(X)

df_pca_raw = pd.DataFrame(X_pca_raw, columns=['PC1', 'PC2'])
df_pca_raw['target'] = y

#with standardisation
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca_scaled = PCA(n_components=2)
X_pca_scaled = pca_scaled.fit_transform(X_scaled)

df_pca_scaled = pd.DataFrame(X_pca_scaled, columns=['PC1', 'PC2'])
df_pca_scaled['target'] = y

#plot
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

#PCA without standardization
for target in df_pca_raw['target'].unique():
    subset = df_pca_raw[df_pca_raw['target'] == target]
    axes[0].scatter(subset['PC1'], subset['PC2'], label=f'Class {target}', alpha=0.7)
axes[0].set_title('PCA Without Standardization')
axes[0].set_xlabel('Principal Component 1')
axes[0].set_ylabel('Principal Component 2')
axes[0].legend()

#PCA after standardization
for target in df_pca_scaled['target'].unique():
    subset = df_pca_scaled[df_pca_scaled['target'] == target]
    axes[1].scatter(subset['PC1'], subset['PC2'], label=f'Class {target}', alpha=0.7)
axes[1].set_title('PCA After Standardization')
axes[1].set_xlabel('Principal Component 1')
axes[1].set_ylabel('Principal Component 2')
axes[1].legend()

plt.tight_layout()
plt.show()

#variances
print("Explained variance ratio (without scaling):", pca_raw.explained_variance_ratio_)
print("Explained variance ratio (with scaling):", pca_scaled.explained_variance_ratio_)