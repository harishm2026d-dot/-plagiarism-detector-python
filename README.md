# Plagiarism Detector using Python

A simple Python script that compares the text contents of two files and calculates their percentage similarity using the built-in `difflib` library.

---

## 📌 Features
- **Zero External Dependencies:** Built using Python's standard library (`difflib`).
- **File Comparison:** Reads two text files directly from the directory.
- **Percentage Score:** Uses `SequenceMatcher` to compute the ratio of matching sequences and outputs the similarity percentage.

---

## 🛠️ Built With
- **Language:** Python 3.x
- **Core Module:** `difflib` (`SequenceMatcher`)

---

## 📂 Project Structure
```text
├── main.py        # Main Python script
├── demo1.txt      # First text file
├── demo2.txt      # Second text file
└── README.md      # Project documentation
