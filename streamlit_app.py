import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Acceuil", icon="👋"),
        st.Page("app_pages/predict.py", title="prediction", icon="📈"),
        st.Page("app_pages/prediction_manuel.py", title="prediction manuel", icon="📈"),
    ]
)
page.run()
