import streamlit as st
import json
import os

USERS_FILE = "users.json"

# -------------------- User Storage --------------------
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

# -------------------- Background --------------------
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

# -------------------- Login Page --------------------
def login_page():
    set_background("https://static.vecteezy.com/system/resources/thumbnails/008/455/742/small/world-ecology-world-environment-day-world-earth-day-and-saving-environment-photo.jpg")
    st.title("Stress Monitoring and Health Advisory System")
    st.title("Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    users = load_users()

    if st.button("Login"):
        if username in users and users[username] == password:
            st.session_state.logged_in = True
            st.session_state.username = username

            # ✅ Updated query param handling
            st.query_params["page"] = "main"
            st.rerun()
        else:
            st.error("Invalid username or password")

    if st.button("Go to Register"):
        st.query_params["page"] = "register"
        st.rerun()

# -------------------- Register Page --------------------
def register_page():
    set_background("https://static.vecteezy.com/system/resources/thumbnails/066/925/825/small/the-earth-is-surrounded-by-green-trees-photo.jpeg ")
    st.title("Register Page")

    new_username = st.text_input("New Username")
    new_password = st.text_input("New Password", type="password")

    users = load_users()

    if st.button("Register"):
        if new_username in users:
            st.error("Username already exists!")
        else:
            users[new_username] = new_password
            save_users(users)
            st.success("Registration successful! Please login.")

    if st.button("Back to Login"):
        st.query_params["page"] = "login"
        st.rerun()

# -------------------- Logout --------------------
def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""

    # ✅ Updated navigation
    st.query_params["page"] = "login"
    st.rerun()