# Plagiarism Detector Web App 🔍

An interactive web application built with **Python**, **Streamlit**, and Python's built-in **`difflib`** library that calculates the text similarity percentage between two inputs.

---

## 🚀 Live Demo
🔗 **[View Live Web App](https://your-app-url.streamlit.app/)** *(Replace with your actual Streamlit link)*

---

## 📌 Features
* **Interactive UI:** Enter or paste two pieces of text directly into the web interface.
* **Instant Calculation:** Computes text similarity in real-time on button click.
* **Built-in Sequence Matching:** Uses Python's native `difflib.SequenceMatcher` without heavy external machine learning dependencies.
* **Responsive Feedback:** Displays color-coded similarity status alerts based on the match percentage.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Framework:** Streamlit
* **Core Algorithm:** `difflib` (`SequenceMatcher`)
* **Deployment:** Streamlit Community Cloud

---

## 📂 Project Structure
```text
├── app.py              # Main Streamlit application
├── requirements.txt    # Deployment dependencies (streamlit)
└── README.md           # Documentation
