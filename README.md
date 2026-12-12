# West Africa Climate / Climat de l'Afrique de l'Ouest

## English

A desktop climate dashboard for Senegal and its neighboring countries: Mauritania, Mali, Guinea, Guinea-Bissau, and The Gambia. It shows each country's capital, with estimated monthly climate values.

### Features

- Select a capital from the sidebar or map.
- Switch the interface between English and French.
- View annual summaries and monthly temperature, rainfall, and sunshine charts.
- Compare two cities and switch temperature units between °C and °F.
- Search for a place on the map and save the chart as a PNG.
- Add notes for each city while the app is open.

### Requirements

- Python 3 with Tk support
- Packages listed in `requirements.txt`
- Internet access to load map tiles and search locations

### Install and run

From this directory, run:

```bash
python3 -m pip install -r requirements.txt
python3 climate.py
```

Use the same Python executable for both commands. For example, if you run the app with `/usr/local/bin/python3`, install its packages with:

```bash
/usr/local/bin/python3 -m pip install -r requirements.txt
/usr/local/bin/python3 climate.py
```

Climate values are illustrative averages, not live observations or official forecasts. Notes are not saved after the app closes.

## Français

Une application de bureau pour consulter le climat du Sénégal et des pays voisins : la Mauritanie, le Mali, la Guinée, la Guinée-Bissau et la Gambie. Elle présente la capitale de chaque pays et des valeurs climatiques mensuelles estimatives.

### Fonctionnalités

- Sélectionner une capitale dans la barre latérale ou sur la carte.
- Basculer l'interface entre le français et l'anglais.
- Consulter les résumés annuels et les graphiques mensuels de température, de précipitations et d'ensoleillement.
- Comparer deux villes et choisir l'unité de température : °C ou °F.
- Rechercher un lieu sur la carte et enregistrer le graphique au format PNG.
- Ajouter des notes pour chaque ville pendant l'utilisation de l'application.

### Prérequis

- Python 3 avec la prise en charge de Tk
- Les paquets indiqués dans `requirements.txt`
- Une connexion Internet pour charger la carte et rechercher des lieux

### Installation et lancement

Depuis ce dossier, exécutez :

```bash
python3 -m pip install -r requirements.txt
python3 climate.py
```

Utilisez le même exécutable Python pour les deux commandes. Par exemple, si vous lancez l'application avec `/usr/local/bin/python3`, installez les paquets avec :

```bash
/usr/local/bin/python3 -m pip install -r requirements.txt
/usr/local/bin/python3 climate.py
```

Les valeurs climatiques sont des moyennes indicatives, et non des observations en temps réel ni des prévisions officielles. Les notes ne sont pas conservées après la fermeture de l'application.
