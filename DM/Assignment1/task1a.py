import pandas as pd
from sklearn.datasets import load_wine

data = load_wine()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = pd.Series(data.target)

print(df.head())

categorical_feature = 'target'

frequency = df[categorical_feature].value_counts().sort_index()
print("Frequency of each category:")
print(frequency)