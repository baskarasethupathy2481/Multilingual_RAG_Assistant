
import requests
import streamlit as st


st.set_page_config(
    page_title="Multilingual RAG Assistant",
    page_icon="🤖"
)

st.title("🤖 Multilingual RAG AI Assistant")

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

question = st.text_area(
    "Ask a question",
    placeholder="What AI skills are required?"
)

if st.button("Ask AI"):

    if uploaded_file is None:
        st.warning("Please upload a PDF.")

    elif not question.strip():
        st.warning("Please enter a question.")

    else:

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        data = {
            "question": question
        }

        response = requests.post(
            "http://backend:8000/ask",
            files=files,
            data=data
        )

        if response.status_code == 200:

            result = response.json()

            st.subheader("🤖 Answer")

            st.write(result["answer"])

            st.subheader("📚 Sources")

            for source in result["sources"]:

                st.write(
                    f"📄 {source['source']} "
                    f"| Page {source['page']}"
                )

        else:
            st.error(
                f"API Error: {response.status_code}"
            )