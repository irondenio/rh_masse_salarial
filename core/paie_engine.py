from conf.paie_cm import *




def calcul_paie(df):
    df = df.copy()



    # Vérification défensive
    if "salaire_base" not in df.columns:
        raise KeyError("La colonne 'salaire_base' est obligatoire")

    df["cnps_employe"] = df["salaire_base"] * TAUX_CNPS_EMPLOYE
    df["cnps_employeur"] = df["salaire_base"] * TAUX_CNPS_EMPLOYEUR

    df["salaire_imposable"] = df["salaire_base"] - df["cnps_employe"]
    df["irpp"] = df["salaire_imposable"].apply(calcul_irpp)

    df["ccf"] = df["salaire_base"] * TAUX_CCF
    df["tdl"] = df["salaire_base"] * TAUX_TDL

    df["retenues"] = (
        df["cnps_employe"] +
        df["irpp"] +
        df["ccf"] +
        df["tdl"]
    )

    df["net_a_payer"] = df["salaire_base"] - df["retenues"]
    df["cout_employeur"] = df["salaire_base"] + df["cnps_employeur"]

    return df
