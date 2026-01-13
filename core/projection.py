def projection_annuelle(df, taux_augmentation=0.05):
    df_proj = df.copy()
    df_proj["salaire_projete"] = df["salaire_base"] * (1 + taux_augmentation)
    return df_proj
