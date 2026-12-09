import streamlit as st

from rdkit import Chem
from rdkit.Chem import AllChem
from stmol import showmol
import py3Dmol
import streamlit as st
import requests
import plotly.graph_objects as go


url = st.secrets["URL"]
prediction = 0

st.header(" Molecule To Target - Binding Affinity Predictor", divider=True)


col1, col2 = st.columns(2)

#with col1:

#with col2:
