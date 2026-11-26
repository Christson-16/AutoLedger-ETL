from pathlib import Path
import pandas as pd

def extract_csv(file_path: str) -> pd.DataFrame:
    """Lit un fichier CSV et retourne un DataFrame Pandas."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {file_path}")
    
    return pd.read_csv(path)
