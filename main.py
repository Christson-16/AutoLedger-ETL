from src.extract import extract_csv
from src.transform import clean_sales_data

INPUT_PATH = "data/input/ventes_novembre.csv"
CLEAN_PATH = "data/output/ventes_propres.csv"
ERROR_PATH = "data/logs/anomalies.csv"

def main() -> None:
    print("=== Démarrage du pipeline AutoLedger-ETL (Jour 1) ===")
    
    # 1. Extraction
    df_brut = extract_csv(INPUT_PATH)
    print(f"[EXTRACT] Lignes brutes lues : {len(df_brut)}")
    
    # 2. Transformation
    df_propre, df_anomalies = clean_sales_data(df_brut)
    
    # 3. Export des résultats
    df_propre.to_csv(CLEAN_PATH, index=False)
    df_anomalies.to_csv(ERROR_PATH, index=False)
    print(f"[TRANSFORM] Ventes valides sauvegardées : {len(df_propre)} -> {CLEAN_PATH}")
    print(f"[AUDIT] Anomalies isolées : {len(df_anomalies)} -> {ERROR_PATH}")
    
    print("\n--- Aperçu des données propres ---")
    print(df_propre.to_string(index=False))

if __name__ == "__main__":
    main()
