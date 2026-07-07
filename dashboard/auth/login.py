import streamlit as st

from data import get_users


def login():

    st.title("🔐 Mentor AI Login")

    st.markdown("---")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        users = get_users()

        if users.empty:

            st.error("Users Sheet Not Found")

            return

        user = users[
            (users["Username"] == username)
            &
            (users["Password"] == password)
            &
            (users["Status"] == "Active")
        ]

        if user.empty:

            st.error("Invalid Username or Password")

            return

        st.session_state["logged_in"] = True

        st.session_state["username"] = username

        st.session_state["role"] = user.iloc[0]["Role"]

        st.session_state["mentor_name"] = user.iloc[0]["Mentor Name"]

        st.rerun()