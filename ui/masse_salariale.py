import streamlit as st
from core.data_loader import load_excel
from core.masse_salariale import calcul_masse_salariale

def show_masse_salariale():
    df = load_excel("employes.xlsx")
    stats = calcul_masse_salariale(df)
    st.json(stats)
