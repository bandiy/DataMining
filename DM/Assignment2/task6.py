import requests
from bs4 import BeautifulSoup
import pandas as pd

#download webpage
url = "http://eecs.qmul.ac.uk/~emmanouilb/income_table.html"
response = requests.get(url)
response.raise_for_status()

#parse html
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table")

#table headers
headers = []
for th in table.find_all("th"):
    headers.append(th.text.strip())

#rable rows
rows = []
for tr in table.find_all("tr")[1:]:  # skip header row
    cells = tr.find_all(["td", "th"])
    row = [c.text.strip() for c in cells]
    rows.append(row)

# to pd
df = pd.DataFrame(rows, columns=headers)

# clean
df = df.replace("", pd.NA)

#show
print(df)
