import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Acceuil", icon="👋"),
        st.Page("app_pages/predict.py", title="Prédiction (SMILES pre-rempli)", icon="🎯"),
        st.Page("app_pages/prediction_manuel.py", title="Prédiction manuelle (saisir libre)", icon="🎯"),
    ]
)
page.run()
