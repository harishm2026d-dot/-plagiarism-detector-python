# Plagiarism Detector 🔍

A lightweight web application built with **Python**, **Streamlit**, and **Scikit-Learn** that computes text similarity between two documents using **TF-IDF Vectorization** and **Cosine Similarity**.

---

## 🚀 Live Demo
🔗 **[View Live App](https://your-app-name.streamlit.app/)** *(Replace with your Streamlit link)*

---

## 📌 Features
- **Semantic Text Matching:** Uses TF-IDF to filter common stop words and focus on meaningful keywords.
- **Cosine Similarity Scoring:** Measures the geometric similarity between text vectors to output a percentage score (0–100%).
- **Interactive UI:** Clean, responsive web interface built with Streamlit.
- **Mobile-Friendly:** Developed and deployable entirely from mobile and cloud environments.

---

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Framework:** Streamlit
- **Machine Learning / NLP:** Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`)

---

## ⚙️ How It Works
1. **Vectorization:** Converts the input texts into numerical vectors using **TF-IDF** (*Term Frequency-Inverse Document Frequency*), weighting unique words higher than generic ones.
2. **Cosine Similarity:** Computes the cosine of the angle between the two document vectors:
   $$\text{Similarity}(A, B) = \frac{A \cdot B}{\Vert{}A\Vert{} \Vert{}B\Vert{}}$$
3. **Score Generation:** Converts the resulting ratio into a clean percentage score.

---

## 💻 Local Setup & Installation

If running locally on a computer or mobile terminal (e.g., Pydroid 3 / Termux):

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/nlp-plagiarism-checker.git](https://github.com/your-username/nlp-plagiarism-checker.git)
   cd nlp-plagiarism-checker
