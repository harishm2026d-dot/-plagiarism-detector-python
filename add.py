from difflib import SequenceMatcher
from PIL import Image
import pytesseract
import streamlit as st

# Custom CSS for Pinterest background
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: url("https://i.pinimg.com/your-image-link-here.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Plagiarism Detector")


# Reads typed text, a .txt file, or text from an image
def get_text(label):
    file = st.file_uploader(
        f"Upload file or photo ({label})", type=["txt", "png", "jpg", "jpeg"]
    )
    text = st.text_area(f"Or enter text ({label})")

    if file:
        if file.type.startswith("image"):
            return pytesseract.image_to_string(Image.open(file))
        return file.read().decode("utf-8")
    return text


doc1 = get_text("Document 1")
doc2 = get_text("Document 2")

if st.button("Check Similarity"):
    if doc1.strip() and doc2.strip():
        score = SequenceMatcher(None, doc1, doc2).ratio() * 100
        st.write(f"The plagiarized content is {score:.2f}%")
    else:
        st.warning("Please provide both inputs.")
