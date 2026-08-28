# Multi-Modal Plagiarism Detector 🔍

An interactive web application built with **Python**, **Streamlit**, and **Tesseract OCR** that checks text similarity across typed text, uploaded text files (`.txt`), and scanned images or photos (`.png`, `.jpg`, `.jpeg`).

---

## 🚀 Live Demo
🔗 **[Launch Plagiarism Detector App](https://a8dwnttrhbemnwa7boguyr.streamlit.app/)**

---

## 📌 Features
* **Multi-Format Input:** Accepts direct text input, text files (`.txt`), or image uploads.
* **Optical Character Recognition (OCR):** Automatically extracts text from photos, documents, and screenshots using `pytesseract`.
* **Instant Similarity Calculation:** Computes text similarity percentage in real time using `difflib.SequenceMatcher`.
* **Lightweight & Fast:** Responsive UI deployed seamlessly on Streamlit Community Cloud.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Web Framework:** Streamlit
* **Image Processing & OCR:** Pillow (PIL), Pytesseract (Tesseract OCR)
* **Algorithm:** `difflib` (`SequenceMatcher`)
* **Deployment:** Streamlit Community Cloud

---

## 📂 Project Structure
```text
├── app.py              # Main Streamlit application
├── requirements.txt    # Python packages (streamlit, Pillow, pytesseract)
├── packages.txt        # System-level dependencies (tesseract-ocr)
└── README.md           # Documentation
