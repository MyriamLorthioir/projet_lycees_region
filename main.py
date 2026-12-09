import pandas as pd

# Données à utiliser : lire les 2 csv avec séparation des ";"

df_resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
    dtype={"uai": str},
)
df_ips_ap_2023 = pd.read_csv(
    "data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype={"uai": str}
)

print(df_resultats)
print(df_ips_ap_2023)
