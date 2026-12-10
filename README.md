# Projet Lycées région	
Analyse des lycées publics et privés des Hauts-de-Fance.


## Étape 1 - Besoin

Région concernée : Hauts-de-France (hdf), départements Nord (59), Pas-de-Calais (62), Picardie (02, 60, 80).

Réponse à la problématique :
Dans la région Hauts-de-France, les lycées privés font-ils mieux que les lycées publics ?

De quels lycées parle-t-on ? Lycées d'enseignement général et technologique de la région, session 2025.

Mieux en quoi ? Taux de mentions au baccalauréat et valeur ajoutée ?

Le niveau social des élèves est-il comparable ? Prise en compte de l'Indice de Position Sociale (IPS).



## Étape 2 - Données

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
Charte graphique de la Région Hauts-de-France : Bleu (Pantone 2945 C) #0050A4 / Vert (Pantone 368 C) #8DC63F

Les deux figures, avec un titre, des axes nommés et la source

## Résultats - restitution
Une seule phrase, avec la population, l'année et l'unité - Le taux de mentions et l'IPS dans la même phrase
L'écart à IPS comparable et la valeur ajoutée moyenne, pas "font mieux"
Les petits effectifs signalés

Le nombre de lycées avant et après la jointure, et les valeurs manquantes comptées
Par secteur : effectif, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne
La corrélation entre l'IPS et le taux de mentions

L'historique : un commit par étape, avec un message qui dit ce qui a changé