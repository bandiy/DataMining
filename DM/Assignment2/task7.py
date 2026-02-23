import requests
from bs4 import BeautifulSoup
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# wikipedia urls
urls = {
    "supervised learning": "https://en.wikipedia.org/wiki/Supervised_learning",
    "unsupervised learning": "https://en.wikipedia.org/wiki/Unsupervised_learning",
    "semi-supervised learning": "https://en.wikipedia.org/wiki/Semi-supervised_learning",
    "association rule learning": "https://en.wikipedia.org/wiki/Association_rule_learning",
    "anomaly detection": "https://en.wikipedia.org/wiki/Anomaly_detection",
    "cluster analysis": "https://en.wikipedia.org/wiki/Cluster_analysis",
    "dimensionality reduction": "https://en.wikipedia.org/wiki/Dimensionality_reduction",
    "regression analysis": "https://en.wikipedia.org/wiki/Regression_analysis",
    "statistical classification": "https://en.wikipedia.org/wiki/Statistical_classification",
    "data warehouse": "https://en.wikipedia.org/wiki/Data_warehouse",
    "online analytical processing": "https://en.wikipedia.org/wiki/Online_analytical_processing"
}

#scrape
documents = []

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

for title, url in urls.items():
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    content_div = soup.find("div", {"class": "mw-parser-output"})

    if content_div is None:
        print(f"Warning: Could not find main content for {title}. Trying fallback…")
        paragraphs = soup.find_all("p")  # fallback
    else:
        paragraphs = content_div.find_all("p")

    text = " ".join([
        p.get_text(strip=True)
        for p in paragraphs
        if p.get_text(strip=True)
    ])

    documents.append(text)

df = pd.DataFrame({"title": list(urls.keys()), "text": documents})
print(df.head())


#tf idf 
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(df["text"])

print("TF–IDF matrix shape:", X.shape)

#elbow method
inertia_values = []
K_values = range(2, 10)

for k in K_values:
    model = KMeans(n_clusters=k, random_state=0)
    model.fit(X)
    inertia_values.append(model.inertia_)

#plot elbow
plt.figure(figsize=(7,4))
plt.plot(K_values, inertia_values, marker='o')
plt.xlabel("Number of clusters (k)")
plt.ylabel("Inertia (within-cluster sum of squares)")
plt.title("Elbow Method for Choosing k")
plt.grid(True)
plt.show()

#choose k
k = 5   # K VALUE
final_model = KMeans(n_clusters=k, random_state=0)
final_labels = final_model.fit_predict(X)

df["cluster"] = final_labels

print(df[["title", "cluster"]])