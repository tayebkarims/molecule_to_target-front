import streamlit as st

from rdkit import Chem
from rdkit.Chem import AllChem
from stmol import showmol
import py3Dmol
import streamlit as st
import requests
import plotly.graph_objects as go


#url = st.secrets["URL"]


st.header(" Molecule To Target - Prédicteur d'affinité", divider=True)


st.set_page_config(page_title="Explorateur ChEMBL 3D", page_icon="🧬")

# --- PRÉSENTATION DU PROJET ---
st.title("🧬 Prédir l'affinité entre une molécule et un récèpteur cible ")

st.markdown("""
Cette application web permet de prédire l'**affinité de liaison** entre un ligand et sa cible biologique parmi une sélection de **538 récepteurs ChEMBL**.
En renseignant simplement une **molécule** (au format `SMILES`), un **récepteur** (comme `CHEMBL1781`) et un **type de mesure** (`Ki`, `EC50`, etc.).
""")
st.markdown("""
L'outil estime leur interaction tout en permettant de visualiser la molécule en 3D.
            """)

st.markdown("""
Un projet conçu pour accélérer le criblage virtuel et l'analyse des interactions médicament-cible.
            """)

col1, col2 = st.columns(2)

with col1:
    st.markdown(
      "**📖 Aide :** [Documentation utilisateur](https://github.com/gabderivoire-ui/molecule_to_target/blob/master/README.md)"
    )


with col2:
    st.markdown(
      "**🔗 Code source :** [Voir le dépôt"
      " GitHub]( https://github.com/gabderivoire-ui/molecule_to_target )"
    )


st.markdown(
    "**✉️ Contact :**\n[Nous contacter](mailto:votre.email@domaine.com)"
    )

st.markdown(
    "**👥 Collaborateurs :** Gabrielle, Ruth, Eloi, Karim"
    )

st.divider()
