import os
import pandas as pd

os.makedirs("data/input", exist_ok=True)

# 1. Fichier CSV de Décembre avec doublons, espaces, casse incohérente et quantités invalides
csv_decembre = """date_vente,client,produit,quantite,prix_unitaire
2026-12-01,  ets kora & fils ,Clavier Mécanique,3,25000
2026-12-01,  ets kora & fils ,Clavier Mécanique,3,25000
2026-12-02,BOUTIQUE CENTRALE,Écran 24 pouces,2,85000
2026-12-03,Cabinet Alpha,Souris Sans Fil,0,12000
2026-12-04,,Câble HDMI,4,3500
2026-12-05,clinique du nord ,Onduleur 1000VA,-1,45000
,Pharmacie Centrale,Imprimante Laser,1,140000
"""

with open("data/input/ventes_decembre.csv", "w", encoding="utf-8") as f:
    f.write(csv_decembre)

# 2. Fichier CSV d'une agence secondaire avec des noms similaires mais mal écrits
csv_agence_nord = """date_vente,client,produit,quantite,prix_unitaire
2026-12-06, boutique centrale ,Onduleur 1000VA,1,45000
2026-12-07,SARL HORIZON,Écran 24 pouces,2,85000
2026-12-08,Hôtel Les Palmiers,Routeur Wi-Fi 6,-5,60000
2026-12-09,Hôtel Les Palmiers,Routeur Wi-Fi 6,3,60000
"""

with open("data/input/ventes_agence_nord.csv", "w", encoding="utf-8") as f:
    f.write(csv_agence_nord)

# 3. Fichier Excel (.xlsx) pour tester l'ingestion multi-formats du Jour 3
df_excel = pd.DataFrame([
    {"date_vente": "2026-12-10", "client": " supermarché azo ", "produit": "Lecteur Code-Barre", "quantite": 4, "prix_unitaire": 32000},
    {"date_vente": "2026-12-10", "client": " supermarché azo ", "produit": "Lecteur Code-Barre", "quantite": 4, "prix_unitaire": 32000},
    {"date_vente": None, "client": "Client Fantôme", "produit": "Câble Réseau", "quantite": 10, "prix_unitaire": 2000},
    {"date_vente": "2026-12-12", "client": "Clinique Du Nord", "produit": "Écran 24 pouces", "quantite": 1, "prix_unitaire": 85000},
])
df_excel.to_excel("data/input/ventes_janvier.xlsx", index=False)

print("3 fichiers sales générés avec succès dans data/input/ !")
