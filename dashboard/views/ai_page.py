import streamlit as st

from services.ai_service import ask_ai


def show_ai_page():

    st.title("🤖 Mentor AI Assistant")

    st.markdown("---")

    prompt = st.text_area(
        "Enter Mentor Observation",
        height=180
    )

    if st.button("Generate AI Response"):

        if prompt.strip() == "":

            st.warning("Please enter observation.")

            return

        with st.spinner("Generating..."):

            answer = ask_ai(prompt)

        st.success("Completed")

        st.markdown("## Gemini Response")

        st.code(answer)