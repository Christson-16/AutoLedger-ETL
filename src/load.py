from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

class DatabaseLoader:
        def __init__(self, db_url: str = "sqlite:///data/autoledger.db", schema_path: str = "sql/schema.sql"):
                self.db_url = db_url
                self.schema_path = Path(schema_path)
                self.engine = create_engine(self.db_url)
                
        def init_database(self) -> None:
                """Lit le fichier schema.sql et exécute les instructions de création de tables."""
                if not self.schema_path.exists():
                        raise FileNotFoundError(f"Fichier de schéma introuvable : {self.schema_path}")
                sql_script = self.schema_path.read_text(encoding="utf-8")
                
                
                # Découpe le script SQL par point-virgule pour exécuter chaque instruction séparément
                statements = [stmt.strip() for stmt in sql_script.split(";") if stmt.strip()]
                with self.engine.begin() as conn:
                        for statement in statements:
                                conn.execute(text(statement))
                                
        def load_sales(self, df: pd.DataFrame) -> int:
                """Insère les lignes valides du DataFrame dans ventes_validees.

                Ignore les doublons grâce à la contrainte UNIQUE et retourne
                le nombre de lignes réellement ajoutées.
                """
                if df.empty:
                        return 0

                insert_query = text("""
                        INSERT OR IGNORE INTO ventes_validees
                                (date_vente, client, produit, quantite, prix_unitaire, montant_total)
                        VALUES (:date_vente, :client, :produit, :quantite, :prix_unitaire, :montant_total)
                        """)
                records = df.to_dict(orient="records")
                nouvelles_lignes = 0
                with self.engine.begin() as conn:
                        for record in records:
                                result = conn.execute(insert_query, record)
                                # rowcount vaut 1 si la ligne est insérée, 0 si elle est ignorée.
                                nouvelles_lignes += result.rowcount
                return nouvelles_lignes

        def get_summary_by_client(self) -> pd.DataFrame:
                """Calcule le chiffre d'affaires total par client."""
                query = """
                SELECT
                        client,
                        COUNT(*) AS nombre_commandes,
                        SUM(quantite) AS articles_achetes,
                        SUM(montant_total) AS chiffre_affaires_fcfa
                FROM ventes_validees
                GROUP BY client
                ORDER BY chiffre_affaires_fcfa DESC
                """
                with self.engine.connect() as conn:
                        return pd.read_sql_query(text(query), conn)
        