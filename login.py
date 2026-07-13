import streamlit as st
from auth import register_user, login_user

def login_page():

    st.title("🔐 Login")

    menu = st.radio(
        "Select",
        ["Login", "Sign Up"]
    )

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    if menu == "Sign Up":

        if st.button("Create Account"):

            success, message = register_user(
                username,
                password
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    else:

        if st.button("Login"):

            if login_user(username, password):

                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Invalid username or password.")