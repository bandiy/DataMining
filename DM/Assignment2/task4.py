import pandas as pd
import numpy as np
from sklearn.svm import OneClassSVM
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

#load
stocks = pd.read_csv("stocks.csv")
stocks.index = stocks["Date"]
stocks = stocks.drop("Date", axis=1)

#compute delta
N, d = stocks.shape

delta = pd.DataFrame(
    100 * (stocks.iloc[1:].values - stocks.iloc[:-1].values) / stocks.iloc[:-1].values,
    columns=stocks.columns,
    index=stocks.index[1:]
)

#svm
X = delta.values

model = OneClassSVM(nu=0.01, gamma='auto')
labels = model.fit_predict(X)   # -1 = outlier, 1 = inlier

delta["Outlier"] = labels

#plotting
fig = plt.figure(figsize=(14,6))

#scatter
ax1 = fig.add_subplot(1, 2, 1, projection='3d')
colors = np.where(labels == -1, 'red', 'blue')

ax1.scatter(delta["MSFT"], delta["F"], delta["BAC"], c=colors)
ax1.set_xlabel("Microsoft (% change)")
ax1.set_ylabel("Ford (% change)")
ax1.set_zlabel("Bank of America (% change)")
ax1.set_title("One-Class SVM Outlier Detection")

#histogram
ax2 = fig.add_subplot(1, 2, 2)
ax2.hist(labels, bins=[-1.5, -0.5, 0.5, 1.5], edgecolor='black')
ax2.set_xticks([-1, 1])
ax2.set_xticklabels(['Outlier (-1)', 'Inlier (1)'])
ax2.set_xlabel("Label")
ax2.set_ylabel("Frequency")
ax2.set_title("Histogram of Outlier / Inlier Labels")

plt.tight_layout()
plt.show()

#freq counts
unique, counts = np.unique(labels, return_counts=True)
freq = dict(zip(unique, counts))

print("Label frequencies:", freq)

total = len(labels)
outlier_percentage = (freq.get(-1, 0) / total) * 100
print(f"Percentage of data classified as outliers: {outlier_percentage:.2f}%")
