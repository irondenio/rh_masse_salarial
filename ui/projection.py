import streamlit as st
from core.data_loader import load_excel
from core.projection import projection_annuelle

def show_projections():
    taux = st.slider("Taux d’augmentation", 0.0, 0.3, 0.05)
    df = load_excel("employes.xlsx")
    df_proj = projection_annuelle(df, taux)
    st.dataframe(df_proj[["nom", "salaire_projete"]])
