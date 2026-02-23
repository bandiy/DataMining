import pandas as pd
from sklearn.datasets import load_wine

data = load_wine()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = pd.Series(data.target)

median_by_class = df.groupby('target').median()

print("Median of Each Numerical Feature Grouped by Wine Class:\n")
print(median_by_class)