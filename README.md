# Projet Lycées région

Analyse des lycées publics et privés des **Hauts-de-France**.

![figure](figures/carte-hauts-de-france.png)
Source image IGN : https://www.actualitix.com/wp-content/uploads/2017/04/carte-hauts-de-france.jpg



## Besoin et problématique

**Région concernée :** 
    Hauts-de-France (code INSEE `32`), départements de l'Aisne (02), du Nord (59), de l'Oise (60), du Pas-de-Calais (62) et de la Somme (80).

🎯 **Question métier :** 
Dans la région Hauts-de-France, les lycées privés font-ils mieux que les lycées publics ?

De quels lycées parle-t-on ? Lycées d'enseignement général et technologique de la région, session 2025.

Mieux en quoi ? Taux de mentions au baccalauréat et valeur ajoutée ?

Le niveau social des élèves est-il comparable ? Prise en compte de l'Indice de Position Sociale (IPS).



## Données

Utilisation de la librairie pandas, lecture des 2 fichiers csv résultats et IPS des lycées privés et publics au national téléchargés le 09/12/2026.

Fichiers sources placés dans `data/` :
    Indicateurs de résultats des lycées GT : fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv
    Indices de position sociale (IPS) des lycées : fr-en-ips-lycees-ap2023.csv

Filtres sur les données, recherche du nombre de lycées (privés sous contrat vs publics) de la région Hauts-de-France sur la session 2025 (rentrée 2024-2025) avec retrait de 14 établissements comportant des valeurs manquantes (3 du public et 11 du privé) 


> Source : DEPP, data.education.gouv.fr

> Licence Ouverte 2.0

## Installation
    uv venv
    uv pip install -r requirements.txt

## Lancement
    uv run python main.py

## Graphiques - visualisation

**Tableau combiné (Valeurs et effectifs entre parenthèses) :**
| Tranche | Privé sous contrat *(effectif)* | Public *(effectif)* |
| :--- | :---: | :---: |
| **Moins de 110** | 52,7 *(9)* | 52,5 *(94)* |
| **110 à 125** | 67,5 *(13)* | 64,8 *(26)* |
| **125 à 140** | 75,8 *(30)* | 75,2 *(4)* |
| **Plus de 140** | 90,4 *(9)* | — *(0)* |

Utilisation de la charte graphique de la Région Hauts-de-France : Bleu (Pantone 2945 C) #0050A4 / Vert (Pantone 368 C) #8DC63F

![figure](figures/nuage-ips-mentions.png)
![figure](figures/tranches-ips.png)

## Résultats - restitution
**Filtrage :**
    Région Hauts-de-France (`code_region == 32` / `code_region_insee == 32`), session `2025` et rentrée `2024-2025`.

**Valeurs manquantes :** 
    Retrait de 14 établissements comportant des données manquantes sur les indicateurs étudiés (3 dans le public et 11 dans le privé).

**Suivi des effectifs (jointure sur le code UAI) :**
    Lycées avant jointure (résultats valides) : **185**
    Lycées avant jointure (IPS GT valides) : **216**
    Lycées retenus après jointure : **185**

| Secteur | Effectif | Taux mentions moyen | IPS moyen | VA moyenne |
| :--- | :---: | :---: | :---: | :---: |
| **Privé sous contrat** | 61 | 72,8 % | 126,3 | 2,0 |
| **Public** | 124 | 55,8 % | 104,0 | 1,2 |


**Corrélation linéaire entre l'IPS et le taux de mentions :**
    r = 0.84 (forte corrélation positive).


📢 **Dans les 185 lycées d'enseignement général et technologique des Hauts-de-France à la session 2025, les lycées privés sous contrat affichent un taux de mentions moyen supérieur de 17 points à celui des lycées publics (72,8 % contre 55,8 %) mais accueillent des élèves socialement plus favorisés (IPS moyen de 126,3 contre 104,0).**
