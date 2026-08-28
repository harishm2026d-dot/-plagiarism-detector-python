from difflib import SequenceMatcher
import streamlit as st

st.title("Plagiarism Detector")

doc1 = st.text_area("Enter Text 1:", height=150)
doc2 = st.text_area("Enter Text 2:", height=150)

if st.button("Check Similarity"):
    if doc1.strip() and doc2.strip():
        matches = SequenceMatcher(None, doc1, doc2).ratio()
        result = matches * 100
        st.success(f"The plagiarized content is {result:.2f}%")
    else:
        st.warning("Please enter text in both fields.")
