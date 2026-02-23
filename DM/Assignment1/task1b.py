import pandas as pd
from sklearn.datasets import load_wine

data = load_wine()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = pd.Series(data.target)

num_features = df.drop(columns=['target'])

# univariate summaries
# mean
means = num_features.mean()

# std deviation
std_devs = num_features.std()

# multivariate summaries
# correlation matrix
corr_matrix = num_features.corr()

# covariance matrix
cov_matrix = num_features.cov()

print("Univariate Summaries:")
print("\nFeature Means:\n", means)
print("\nFeature Standard Deviations:\n", std_devs)

print("\nMultivariate Summaries:")
print("\nCorrelation Matrix\n", corr_matrix.iloc[:5, :5])
print("\nCovariance Matrix\n", cov_matrix.iloc[:5, :5])