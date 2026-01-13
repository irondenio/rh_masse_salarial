# core/productivite.py
import pandas as pd

def analyse_productivite(df_employes: pd.DataFrame,
                          df_productivite: pd.DataFrame) -> pd.DataFrame:
    """
    Analyse coût / productivité par employé
    """

    # Vérifications minimales
    for col in ["matricule", "salaire_base"]:
        if col not in df_employes.columns:
            raise KeyError(f"Colonne '{col}' absente dans employes.xlsx")

    for col in ["matricule", "heures_travaillees", "unites_produites"]:
        if col not in df_productivite.columns:
            raise KeyError(f"Colonne '{col}' absente dans productivite.xlsx")

    # Calcul productivité réelle
    df_productivite = df_productivite.copy()
    df_productivite["productivite"] = (
        df_productivite["unites_produites"] /
        df_productivite["heures_travaillees"].replace(0, 1)
    )

    # Jointure avec les employés
    df = pd.merge(
        df_employes,
        df_productivite[["matricule", "productivite"]],
        on="matricule",
        how="inner"
    )

    # Coût par point de productivité
    df["cout_par_unite"] = df["salaire_base"] / df["productivite"].replace(0, 1)

    return df
