import pandas as pd

def clean_sales_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Nettoie les données de ventes et sépare les lignes valides des anomalies.
    Retourne un tuple : (df_propre, df_anomalies)
    """
    
    # 1. Suppression des doublons exacts (la 2e ligne Boutique Centrale disparaît)
    df = df.drop_duplicates()
    
    # 2. Normalisation du texte sur la colonne client
    df["client"] = df["client"].str.strip().str.title()
    df["produit"] = df["produit"].str.strip().str.title()

    
    # 3. Détection des lignes invalides (date manquante OU quantité <= 0)
    condition_erreur = df["date_vente"].isna() | (df["quantite"] <= 0)
    df_anomalies = df[condition_erreur].copy()
    df_propre = df[~condition_erreur].copy()
    
    # 4. Calcul du montant total uniquement sur les ventes valides
    df_propre["montant_total"] = df_propre["quantite"] * df_propre["prix_unitaire"]
    
    return df_propre, df_anomalies