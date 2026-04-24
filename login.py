import streamlit as st
from auth import login_page, register_page, logout

# ✅ Use stable API instead of experimental
query_params = st.query_params
current_page = query_params.get("page", "login")

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

# Authentication handling
if not st.session_state.logged_in:
    if current_page == "register":
        register_page()
    else:
        login_page()
    st.stop()

# Logout button
st.sidebar.button("Logout", on_click=logout)

# Background image function
def set_background(image_url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{image_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Apply background
set_background("https://www.vecteezy.com/photo/48776436-be-healthy-advice-on-pink-sticky-note-near-stethoscope-and-tablets")