import requests
import pandas as pd

query = """
[out:json][timeout:25];
area(3606503869)->.searchArea;

(
  node["office"="lawyer"](area.searchArea);
  way["office"="lawyer"](area.searchArea);
  node["amenity"="lawyer"](area.searchArea);
  way["amenity"="lawyer"](area.searchArea);
);

out center tags;
"""

url = "https://overpass-api.de/api/interpreter"
response = requests.post(url, data=query)
data = response.json()

rows = []
for el in data['elements']:
    tags = el.get('tags', {})
    rows.append({
        "name": tags.get("name"),
        "phone": tags.get("phone"),
        "email": tags.get("email"),
        "website": tags.get("website"),
        "address": tags.get("addr:street"),
    })

df = pd.DataFrame(rows)
df.to_csv("kijitonyama_lawyers.csv", index=False)
