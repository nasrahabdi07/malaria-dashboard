import requests
import pandas as pd

url = "https://api.worldbank.org/v2/country/KEN;UGA;TZA/indicator/SH.MLR.INCD.P3"
response = requests.get(url, params={"format": "json", "per_page": 500}, timeout=30)
records = response.json()[1]

rows = []
for record in records:
    rows.append({
        "Country": record["country"]["value"],
        "Year": int(record["date"]),
        "Cases per 1,000": record["value"],
    })

df = pd.DataFrame(rows)
df = df.dropna()
df = df.sort_values(["Country", "Year"])
df.to_csv("malaria.csv", index=False)

print(df.head())
print("Number of rows:", len(df))