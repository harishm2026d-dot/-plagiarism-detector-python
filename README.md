# Multi-Modal Plagiarism Detector 🔍

An interactive web application built with **Python**, **Streamlit**, and **Tesseract OCR** that checks text similarity across typed text, uploaded text files (`.txt`), and scanned images/photos (`.png`, `.jpg`, `.jpeg`).

---

## 🚀 Live Demo
🔗 **[View Live Web App](https://your-app-url.streamlit.app/)** *(Replace with your actual Streamlit link)*

---

## 📌 Features
* **Multi-Format Input:** Accepts direct text input, text files (`.txt`), or image uploads.
* **Optical Character Recognition (OCR):** Extracts text from images and screenshots automatically using `pytesseract`.
* **Instant Similarity Calculation:** Computes text similarity percentage in real time using `difflib.SequenceMatcher`.
* **Zero Heavy ML Overhead:** Fast, lightweight execution suitable for cloud and mobile deployment.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Web Framework:** Streamlit
* **Image Processing & OCR:** Pillow (PIL), Pytesseract (Tesseract OCR)
* **Algorithm:** `difflib` (`SequenceMatcher`)
* **Hosting:** Streamlit Community Cloud

---

## 📂 Project Structure
```text
├── app.py              # Main Streamlit application
├── requirements.txt    # Python packages (streamlit, Pillow, pytesseract)
├── packages.txt        # System-level dependencies (tesseract-ocr)
└── README.md           # Documentation
