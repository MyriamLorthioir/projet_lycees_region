import matplotlib.pyplot as plt
import pandas as pd

# EXTRACTION DES DONNÉES :
# Données à utiliser : lire les 2 csv avec séparation des ";", code uai en texte
df_resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
    dtype={"uai": str},
)
df_ips_ap_2023 = pd.read_csv(
    "data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype={"uai": str}
)
# print(df_resultats.shape)
# print(df_ips_ap_2023.shape)


# FILTRAGE NETTOYAGE ET JOINTURE :
# Je copie mes df
df_resultats = df_resultats.copy()
df_ips_ap_2023 = df_ips_ap_2023.copy()

# Filtres région HDF et année 2025 (choix d'utilisation du 'code région (insee)' == 32 pour identifier toute la région)
resultats_region_hdf = df_resultats[(df_resultats["code_region"] == 32)]
ips_region_hdf = df_ips_ap_2023[(df_ips_ap_2023["code_region_insee"] == 32)]

resultats_hdf_2025 = resultats_region_hdf[(resultats_region_hdf["annee"] == 2025)]
ips_hdf_2025 = ips_region_hdf[(ips_region_hdf["rentree_scolaire"] == "2024-2025")]

# print(resultats_region_hdf)
# print(ips_region_hdf)

# print(resultats_hdf_2025.shape)
# print(ips_hdf_2025.shape)

# Je conserve les colonnes nécessaires à l'analyse :
resultats_hdf_2025_col = resultats_hdf_2025[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]
ips_hdf_2025_col = ips_hdf_2025[["uai", "ips_voie_gt"]]

# print(resultats_hdf_2025_col.shape)
# print(ips_hdf_2025_col.shape)

# Je cherche les valeurs manquantes
resultats_hdf_2025_manq = resultats_hdf_2025_col.isna().sum()
print(
    f"Valeurs manquantes dans le fichier des résultats (HDF 2025) : {resultats_hdf_2025_manq}"
)
ips_hdf_2025_manq = ips_hdf_2025_col.isna().sum()
print(
    f"Valeurs manquantes dans le fichier des IPS (HDF 2024-2025) : {ips_hdf_2025_manq}"
)

# Je retire les valeurs manquantes (lycées sans valeur ajoutée ou sans IPS)
resultats_hdf_2025_ok = resultats_hdf_2025_col.dropna(subset=["va_men_total"])
ips_hdf_2025_ok = ips_hdf_2025_col.dropna(subset=["ips_voie_gt"])

# Je fusionne les col via l'identifiant unique des lycées : col 'uai'
print(f"\nEffectifs avant jointure (résultats) : {len(resultats_hdf_2025_ok)} lycées")
print(f"\nEffectifs avant jointure (IPS) : {len(ips_hdf_2025_ok)} lycées")

resultats_hdf_2025_ips = pd.merge(resultats_hdf_2025_ok, ips_hdf_2025_ok, on="uai")
# print(resultats_hdf_2025_ips)

print(f"Effectif après jointure (retenus): {len(resultats_hdf_2025_ips)} lycées")

print(
    f"Nombre d'établissements pris en compte pour les Hauts-de-France en 2025 (retenus) : {len(resultats_hdf_2025_ips)} / {len(resultats_hdf_2025_col)}"
)

# CALCULS STATISTIQUES PAR SECTEUR (public / privé) moyennes
# Regroupement (.groupby) pour avoir les lycées par secteur et agrégation (.agg) sur plusieurs col
synthese_secteur = resultats_hdf_2025_ips.groupby("secteur").agg(
    effectif=("uai", "count"),
    taux_mentions_moyen=("taux_men_total", "mean"),
    ips_moyen=("ips_voie_gt", "mean"),
    va_moyenne=("va_men_total", "mean"),
)

print(f"Résultats par secteur (HDF 2025) : {round(synthese_secteur, 1)}")

# Calcul du coefficient de corrélation linéaire entre l'IPS et le taux de mentions
correlation = resultats_hdf_2025_ips["ips_voie_gt"].corr(
    resultats_hdf_2025_ips["taux_men_total"]
)
print(f"\nCorrélation entre l'IPS et le taux de mentions : {correlation:.2f}")

# GRAPHIQUES
# Figure 1 : Nuage de points (IPS vs taux de mentions)
# Charte graphique de la Région HDF : Bleu (Pantone 2945 C) #0050A4 / Vert (Pantone 368 C) #8DC63F
couleurs = {"public": "tab:blue", "privé sous contrat": "tab:green"}

for secteur in ["public", "privé sous contrat"]:
    groupe = resultats_hdf_2025_ips[resultats_hdf_2025_ips["secteur"] == secteur]
    plt.scatter(
        groupe["ips_voie_gt"],
        groupe["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )

plt.title("Hauts-de-France (2025) : IPS et taux de mentions des lycées GT")
plt.xlabel("IPS de la voie générale et technologique (rentrée 2024-2025)")
plt.ylabel("Taux de mentions, en %")
plt.legend()
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()

# Figure 2 : Taux de mentions moyen par tranche d'IPS et par secteur
bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
resultats_hdf_2025_ips["tranche"] = pd.cut(
    resultats_hdf_2025_ips["ips_voie_gt"], bins=bornes, labels=noms
)

moyennes = resultats_hdf_2025_ips.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print(tableau.round(1))
print(
    resultats_hdf_2025_ips.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()
)

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])

############################################################
# Ajouter les effectifs dans le graphique (public)
############################################################

FONTSIZE_EFFECTIFS = 8
ECART_RECTANGLE_EFFECTIF = 2
COLOR_EFFECTIFS = "black"
DECALAGE_EFFECTIFS_PRIVES = 0.25


ips_moyens_publics = tableau["public"].tolist()
effectifs_public = (
    resultats_hdf_2025_ips.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["public"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_publics, effectifs_public):
    plt.annotate(
        f"n={effectif}",
        (compteur, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1

############################################################
# Ajouter les effectifs dans le graphique (prive)
############################################################
ips_moyens_prives = tableau["privé sous contrat"].tolist()
effectifs_prives = (
    resultats_hdf_2025_ips.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["privé sous contrat"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_prives, effectifs_prives):
    plt.annotate(
        f"n={effectif}",
        (compteur - DECALAGE_EFFECTIFS_PRIVES, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1


plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.show()
