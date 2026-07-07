import streamlit as st


def logout():

    if st.sidebar.button("🚪 Logout"):

        st.session_state.clear()

        st.rerun()