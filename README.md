# AutoLedger-ETL

Pipeline ETL en Python qui nettoie des fichiers de ventes (CSV) contenant des erreurs, isole les lignes invalides, charge les ventes valides dans SQLite sans doublons, puis calcule le chiffre d'affaires par client.

## Fonctionnement

1. **Extract** (`src/extract.py`) : lecture du CSV brut `data/input/ventes_novembre.csv`.
2. **Transform** (`src/transform.py`) : nettoyage des données. Les lignes valides et les anomalies sont séparées, et les anomalies sont enregistrées dans `data/logs/anomalies.csv`.
3. **Load** (`src/load.py`, `sql/schema.sql`) : insertion dans la base SQLite `data/autoledger.db`.
4. **Analyse** : requête SQL qui renvoie le chiffre d'affaires par client.

## Idempotence

La table `ventes_validees` a une contrainte `UNIQUE(date_vente, client, produit, quantite, prix_unitaire)`, ainsi que des contraintes `CHECK` (quantité > 0, prix >= 0). Relancer le pipeline sur le même fichier n'ajoute aucun doublon : le second passage affiche `Nouvelles ventes insérées en base SQL : 0`.

## Installation et lancement

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_dirty_data.py   # génère des données de test (fictives)
python main.py
```

## Exemple de sortie
=== DÉMARRAGE DU PIPELINE AUTOLEDGER-ETL ===
Lignes brutes lues : 6
Dimension :  (6, 5)
Lignes valides : 3 | Anomalies isolées : 2
Nouvelles ventes insérées en base SQL : 0

=== BILAN CHIFFRE D'AFFAIRES PAR CLIENT (DEPUIS SQL) ===
           client  nombre_commandes  articles_achetes  chiffre_affaires_fcfa
 Clinique Du Nord                 1                 2                90000.0
  Ets Kora & Fils                 1                 1                85000.0
Boutique Centrale                 1                 2                50000.0

## Structure

main.py point d'entrée du pipeline
generate_dirty_data.py génère des CSV de test avec des erreurs
src/extract.py extraction
src/transform.py nettoyage
src/load.py chargement SQLite et bilan
sql/schema.sql schéma de la base

## Technologies

Python, pandas, SQLite, SQL. Les données du dépôt sont fictives.
