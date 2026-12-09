import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/home.py", title="Hello", icon="👋"),
        st.Page("app_pages/predict.py", title="Plotting demo", icon="📈"),
    ]
)
page.run()
