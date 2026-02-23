import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import pearsonr

#lead
df = pd.read_csv("shoesize.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

print("First few rows of the dataset:")
print(df.head())

#clean
df['gender'] = df['gender'].astype(str).str.strip().str.lower()
df['gender'] = df['gender'].replace({'f': 'female', 'm': 'male'})

print("\nUnique Gender Values:", df['gender'].unique())

#split data
female_df = df[df['gender'] == 'female']
male_df   = df[df['gender'] == 'male']

print("\nNumber of Female records:", len(female_df))
print("Number of Male records:", len(male_df))

#plt
plt.figure(figsize=(12, 5))

#female
plt.subplot(1, 2, 1)
plt.scatter(female_df['size'], female_df['height'], color='hotpink', alpha=0.7)
plt.title('Shoe Size vs Height (Female)')
plt.xlabel('Shoe Size')
plt.ylabel('Height (inches)')

#male
plt.subplot(1, 2, 2)
plt.scatter(male_df['size'], male_df['height'], color='blue', alpha=0.7)
plt.title('Shoe Size vs Height (Male)')
plt.xlabel('Shoe Size')
plt.ylabel('Height (inches)')

plt.tight_layout()
plt.show()

#pearson correlation
if len(female_df) >= 2 and len(male_df) >= 2:
    corr_female, pval_female = pearsonr(female_df['size'], female_df['height'])
    corr_male, pval_male = pearsonr(male_df['size'], male_df['height'])
    
    print("\nPearson Correlation Coefficients:")
    print(f"Female: r = {corr_female:.3f}, p-value = {pval_female:.3e}")
    print(f"Male:   r = {corr_male:.3f}, p-value = {pval_male:.3e}")
