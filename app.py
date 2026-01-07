import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="Adaptive Learning Demo")

st.title("📚 Adaptive Learning App")

if "level" not in st.session_state:
    st.session_state.level = "Easy"

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    mode = st.radio("Choose mode", ["Summary", "Quiz", "Adaptive"])

    if mode == "Summary":
        st.write(text[:600] + "...")

    elif mode == "Quiz":
        answer = st.radio(
            "What is adaptive learning?",
            ["A database", "A personalized learning system", "A browser"]
        )
        if st.button("Submit"):
            if answer == "A personalized learning system":
                st.success("Correct")
            else:
                st.error("Wrong")

    elif mode == "Adaptive":
        st.write("Current level:", st.session_state.level)
        user = st.text_input("Explain adaptive learning")

        if st.button("Submit answer"):
            if "personal" in user.lower():
                st.session_state.level = "Medium"
                st.success("Level up!")
            else:
                st.error("Try again")
