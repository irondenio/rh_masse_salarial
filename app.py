import streamlit as st
from ui.dashboards import show_dashboard
from ui.employes import show_employes
from ui.masse_salariale import show_masse_salariale
from ui.projection import show_projections
from ui.productivite import show_productivite
from ui.paie import show_paie
from pathlib import Path

LOGO_PATH = Path(__file__).resolve().parent / "assets/copyrights.png"
st.image(str(LOGO_PATH), width=150)
st.markdown("© 2026 SEAHORSE.")

st.set_page_config(page_title="SIRH – Masse salariale", layout="wide")
st.title("SIRH – Application de gestion et d'analyse des données RH")

st.subheader("Analyse de la Masse Salariale et Reporting RH")

st.subheader("Auteur: Anthony DJOUMBISSI")

menu = st.sidebar.radio(
    "Menu",
    [
        "Dashboard Direction",
        "Employés",
        "Masse salariale",
        "Projections",
        "Productivité",
        "Paie & Bulletins"
    ]
)

if menu == "Dashboard Direction":
    show_dashboard()
elif menu == "Employés":
    show_employes()
elif menu == "Masse salariale":
    show_masse_salariale()
elif menu == "Projections":
    show_projections()
elif menu == "Productivité":
    show_productivite()
elif menu == "Paie & Bulletins":
    show_paie()

import streamlit as st
from pathlib import Path

LOGO_PATH = Path("assets/logo.png")

def afficher_presentation():
    col1, col2 = st.columns([1, 4])

    with col1:
        st.image(str(LOGO_PATH), width=120)

    with col2:
        st.markdown("""
        ### 📊 Reporting RH – Masse salariale
        **Direction des Ressources Humaines**

        Analyse consolidée de la masse salariale, de la productivité
        et des projections financières.
        """)




LOGO_PATH = Path(__file__).resolve().parent / "assets/porte drapeau SEAHORSE.png"
st.image(str(LOGO_PATH), width=150)
