import streamlit as st
import pandas as pd
import pdfplumber
import ollama
import os

st.set_page_config(page_title="📊 Financial Q&A Assistant", layout="wide")

st.title("📄 Financial Document Q&A Assistant")

# Upload Section
uploaded_file = st.file_uploader("Upload a financial document (PDF or Excel)", type=["pdf", "xlsx"])

document_text = ""

if uploaded_file is not None:
    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "pdf":
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                document_text += page.extract_text() + "\n"
        st.success("✅ PDF extracted successfully!")

    elif file_type == "xlsx":
        df = pd.read_excel(uploaded_file)
        document_text = df.to_string()
        st.success("✅ Excel extracted successfully!")

    st.subheader("📃 Extracted Content Preview")
    st.text_area("Document Content", document_text[:2000] + "...", height=200)

    # Chat Section
    st.subheader("💬 Ask Questions")
    user_question = st.text_input("Enter your question about the financial data:")

    if st.button("Get Answer") and user_question:
        try:
            response = ollama.chat(
                model="gemma3",  # or llama2/llama3 if available locally
                messages=[{"role": "user", "content": f"Document:\n{document_text}\n\nQuestion: {user_question}"}]
            )
            answer = response["message"]["content"]
            st.success("✅ Answer Generated")
            st.write(answer)

        except Exception as e:
            st.error(f"⚠️ Error: {e}")
else:
    st.info("Please upload a PDF or Excel file to begin.")
