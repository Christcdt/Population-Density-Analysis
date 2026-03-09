# 🗺️ Analyse de densité de population - Carte choroplèthe

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Pandas-2.3.3-orange)
![Folium](https://img.shields.io/badge/Folium-0.18.0-green)
![Requests](https://img.shields.io/badge/Requests-2.32.3-red)

## Description

Projet d'analyse et de visualisation de données : à partir d'un fichier CSV contenant des données de population, ce script Python génère une **carte choroplèthe** interactive pour visualiser la densité de population par région/département.

Une carte choroplèthe est une carte où les zones sont colorées selon une valeur statistique (ici, la densité de population).


##  Exemple de résultat

<img src="output/carte.png" alt="Carte de densité" width="600">

## Technologies utilisées

- **Python 3.x** - Langage principal
- **Pandas 2.3.3** - Manipulation et nettoyage des données CSV
- **Folium 0.18.0** - Création de cartes interactives
- **Requests 2.32.3** - Récupération de données (API, fichiers distants)
- **Jupyter Notebook** - Développement et tests

## Fonctionnalités

- ✅ **Importation et nettoyage** de données CSV brutes
- ✅ **Récupération de données** via API avec Requests
- ✅ **Création de carte choroplèthe interactive** avec Folium
- ✅ **Personnalisation** : échelle de couleurs, légende, popups
- ✅ **Export** de la carte au format HTML