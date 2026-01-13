def calcul_masse_salariale(df):
    return {
        "masse_brute": df["salaire_base"].sum(),
        "effectif": len(df),
        "salaire_moyen": df["salaire_base"].mean()
    }
