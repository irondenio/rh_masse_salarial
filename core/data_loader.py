import pandas as pd
import os
from conf.settings import DATA_DIR

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def load_excel(filename: str) -> pd.DataFrame:
    path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(path):
        raise FileNotFoundError(f"Fichier manquant : {path}")

    df = pd.read_excel(path)
    df = normalize_columns(df)

    return df

# core/data_loader.py

def charger_employes():
    return pd.read_excel("data/employes.xlsx")

def charger_productivite():
    return pd.read_excel("data/productivite.xlsx")
