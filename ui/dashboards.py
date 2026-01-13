import streamlit as st
from core.data_loader import load_excel
from core.masse_salariale import calcul_masse_salariale

def show_dashboard():
    df = load_excel("employes.xlsx")
    stats = calcul_masse_salariale(df)

    st.title("Dashboard Direction")
    st.metric("Effectif", stats["effectif"])
    st.metric("Masse salariale", f"{stats['masse_brute']:,.0f} FCFA")
    st.metric("Salaire moyen", f"{stats['salaire_moyen']:,.0f} FCFA")
