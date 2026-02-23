import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("country-income.csv")

print("Original Dataset:")
print(df.head())
print("\nShape:", df.shape)
print("\nMissing values before cleaning:\n", df.isna().sum())

num_cols = df.select_dtypes(include=['int64', 'float64']).columns
cat_cols = df.select_dtypes(include=['object']).columns

print("\nNumerical Columns:", list(num_cols))
print("Categorical Columns:", list(cat_cols))

num_imputer = SimpleImputer(strategy='mean')
df[num_cols] = num_imputer.fit_transform(df[num_cols])

label_encoder = LabelEncoder()

for col in cat_cols:
    df[col] = label_encoder.fit_transform(df[col].astype(str))

print("\nCleaned Dataset:")
print(df.head())
print("\nShape after cleaning:", df.shape)
print("\nMissing values after cleaning:\n", df.isna().sum())