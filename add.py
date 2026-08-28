import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

text1 = st.text_area("First Document")
text2 = st.text_area("Second Document")

if st.button("Check"):
    matrix = TfidfVectorizer().fit_transform([text1, text2])
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100
    st.write(f"Similarity: {score:.2f}%")
