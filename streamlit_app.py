import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Home", icon="👋"),
        st.Page("app_pages/predict.py", title="predict", icon="📈"),
    ]
)
page.run()
