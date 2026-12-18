from src.extract import extract_csv
from src.transform import clean_sales_data
from src.load import DatabaseLoader

INPUT_PATH = "data/input/ventes_novembre.csv"
ERROR_PATH = "data/logs/anomalies.csv"
DB_URL = "sqlite:///data/autoledger.db"

def main() -> None :
    print("=== DÉMARRAGE DU PIPELINE AUTOLEDGER-ETL ===")
    
    # 1. EXTRACT : Lecture des données brutes
    df_brut = extract_csv(INPUT_PATH)
    print(f"Lignes brutes lues : {len(df_brut)}")
    print("Dimension : ", df_brut.shape)
    # 2. TRANSFORM : Nettoyage et séparation des anomalies
    df_propre, df_anomalies = clean_sales_data(df_brut)
    import os
    os.makedirs(os.path.dirname(ERROR_PATH) or '.', exist_ok=True)
    df_anomalies.to_csv(ERROR_PATH, index=False)
    print(f"Lignes valides : {len(df_propre)} | Anomalies isolées : {len(df_anomalies)}")
    
    # 3. LOAD : Initialisation de la base et chargement sécurisé
    loader = DatabaseLoader(db_url=DB_URL)
    loader.init_database()
    nb_ajouts = loader.load_sales(df_propre)
    print(f"Nouvelles ventes insérées en base SQL : {nb_ajouts}")
    
    # 4. ANALYSE : Lecture du bilan consolidé depuis SQL
    print("\n=== BILAN CHIFFRE D'AFFAIRES PAR CLIENT (DEPUIS SQL) ===")
    df_bilan = loader.get_summary_by_client()
    print(df_bilan.to_string(index=False))
   
if __name__ == "__main__":
 main()
