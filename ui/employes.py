import streamlit as st
from core.data_loader import load_excel

def show_employes():
    st.title("Employés")
    df = load_excel("employes.xlsx")
    st.dataframe(df)
