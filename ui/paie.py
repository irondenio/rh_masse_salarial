import streamlit as st
from core.data_loader import load_excel
from core.paie_engine import calcul_paie

def show_paie():
    df = load_excel("employes.xlsx")
    df_paie = calcul_paie(df)
    st.dataframe(df_paie)
