import pandas as pd
import folium
import requests, json

# 1. Charger le dataset UNESCO
df = pd.read_csv("BaseDoneeCarte.csv")

# 2. Grouper le nombre de sites par pays
pays_asie = [
    "Afghanistan", "Armenia", "Azerbaijan", "Bahrain", "Bangladesh",
    "Bhutan", "Brunei", "Cambodia", "China", "Cyprus", "Georgia",
    "India", "Indonesia", "Iran", "Iraq", "Israel", "Japan",
    "Jordan", "Kazakhstan", "Kuwait", "Kyrgyzstan", "Laos",
    "Lebanon", "Malaysia", "Maldives", "Mongolia", "Myanmar",
    "Nepal", "North Korea", "Oman", "Pakistan", "Philippines",
    "Qatar", "Russia", "Saudi Arabia", "Singapore", "South Korea",
    "Sri Lanka", "Syria", "Tajikistan", "Thailand", "Timor-Leste",
    "Turkey", "Turkmenistan", "United Arab Emirates", "Uzbekistan",
    "Vietnam", "Yemen"
]

# 3. Corriger les différent nom des pays 
corrections = {
    "Democratic People's Republic of Korea": "North Korea",
    "Republic of Korea": "South Korea",
    "Lao People's Democratic Republic": "Laos",
    "Iran (Islamic Republic of)": "Iran",
    "Viet Nam": "Vietnam"}

# 4. Remplacer par les noms de pays corriger
df["States Names"] = df["States Names"].replace(corrections)

# Separer des lignes contenant plusieurs pays
df_expanded = df.assign(
    country=df["States Names"].str.split(",")
).explode("country")

# Supprimer les espaces
df_expanded["country"] = df_expanded["country"].str.strip()

df_asie = df[df["States Names"].isin(pays_asie)]

sites_par_pays = (
    df_asie.groupby("States Names")
      .size()
      .reset_index(name="nombre_de_sites")
)

# 3. Importer un GeoJSON avec les pays 
url = "https://raw.githubusercontent.com/python-visualization/folium/master/examples/data/world-countries.json"
geojson = json.loads(requests.get(url).text)

# 4. Création de la carte Folium
m = folium.Map(location=[30, 95], zoom_start=3, tiles="cartodbpositron")
    
# 5. Ajouter la couche choroplèthe
folium.Choropleth(
    geo_data=geojson,
    name="choropleth",
    data=sites_par_pays,
    columns=["States Names", "nombre_de_sites"],
    key_on="feature.properties.name",  
    fill_color="YlOrRd",               
    fill_opacity=0.8,
    line_opacity=0.3,
    nan_fill_color="white",
    legend_name="Nombre de sites UNESCO par pays d'Asie"
).add_to(m)

# 6. Afficher la carte
m
