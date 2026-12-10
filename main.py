import pandas as pd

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

# Je copie mes df
df_resultats = df_resultats.copy()
df_ips_ap_2023 = df_ips_ap_2023.copy()

# Filtres région HDF et année 2025 (choix d'utilisation du 'code région (insee)' == 32 pour identifier toute la région)
resultats_region_hdf = df_resultats[(df_resultats["code_region"] == 32)]
ips_region_hdf = df_ips_ap_2023[(df_ips_ap_2023["code_region_insee"] == 32)]

resultats_hdf_2025 = resultats_region_hdf[(resultats_region_hdf["annee"] == 2025)]
ips_hdf_2025 = ips_region_hdf[(ips_region_hdf["rentree_scolaire"] == "2024-2025")]

print(resultats_region_hdf)
print(ips_region_hdf)

# Sur la rentrée scolaire 2024-2025 en HAUTS-DE-FRANCE

print("#####################🐼############################")
print(resultats_hdf_2025.shape)
print(ips_hdf_2025.shape)

# Je conserve certaines col
resultats_hdf_2025_col = resultats_hdf_2025[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]
ips_hdf_2025_col = ips_hdf_2025[["uai", "ips_voie_gt"]]

print(resultats_hdf_2025_col.shape)
print(ips_hdf_2025_col.shape)


# Je cherche les valeurs manquantes
resultats_hdf_2025_manq = resultats_hdf_2025_col.isna().sum()
# print(resultats_hdf_2025_manq)

ips_hdf_2025_manq = ips_hdf_2025_col.isna().sum()
# print(ips_hdf_2025_manq)

# Je retire les valeurs manquantes
resultats_hdf_2025_ok = resultats_hdf_2025_col.dropna(subset=["va_men_total"])
ips_hdf_2025_ok = ips_hdf_2025_col.dropna(subset=["ips_voie_gt"])

# Je fusionne les col
resultats_hdf_2025_ips = pd.merge(resultats_hdf_2025_ok, ips_hdf_2025_ok, on="uai")
# print(resultats_hdf_2025_ips)

print(
    f"Nombre d'établissements pris en compte pour les Hauts-de-France en 2025 : {len(resultats_hdf_2025_ips)} / {len(resultats_hdf_2025_col)}"
)
