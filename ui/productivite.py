# ui/productivite.py
import streamlit as st
from core.productivite import analyse_productivite
from core.data_loader import charger_employes, charger_productivite

def show_productivite():
    st.title("📈 Analyse Productivité & Coûts")

    df_employes = charger_employes()
    df_productivite = charger_productivite()

    df = analyse_productivite(df_employes, df_productivite)

    st.dataframe(df[[
        "matricule",
        "salaire_base",
        "productivite",
        "cout_par_unite"
    ]])

    st.metric(
        "Coût moyen par unité produite",
        f"{df['cout_par_unite'].mean():,.0f} FCFA"
    )
