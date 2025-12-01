import streamlit as st
import summarizer_core as core
import os

st.title("Simple Document Summarizer")

uploaded = st.file_uploader("Upload a .txt or .pdf file", type=["txt", "pdf"])
text_box = st.text_area("Or paste your text here:")

run = st.button("Generate Summary")

if run:

    # If PDF
    if uploaded and uploaded.type == "application/pdf":
        os.makedirs("docs", exist_ok=True)
        pdf_path = os.path.join("docs", uploaded.name)
        with open(pdf_path, "wb") as f:
            f.write(uploaded.read())
        text = None
        out = core.summarize("", file_path=pdf_path)

    # If TXT
    elif uploaded and uploaded.type == "text/plain":
        text = uploaded.read().decode("utf-8")
        out = core.summarize(text)

    # If text box
    else:
        text = text_box
        out = core.summarize(text)

    if (not uploaded) and text.strip() == "":
        st.error("Please upload a file or enter text.")
    else:
        st.subheader("Summary")
        st.write(out)
