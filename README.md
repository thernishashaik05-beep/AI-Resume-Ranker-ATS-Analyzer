# AI-Powered Resume Ranker & ATS Analyzer

## 📌 Introduction

The AI-Powered Resume Ranker & ATS Analyzer is a web application developed using Python and Streamlit. It compares resumes with a job description and calculates an ATS (Applicant Tracking System) match score. The application helps recruiters identify the best candidate by ranking multiple resumes based on their similarity to the job description.

---

## ✨ Features

- Upload one or multiple PDF resumes.
- Extract text from PDF resumes.
- Preprocess text using SpaCy.
- Calculate ATS score using TF-IDF and Cosine Similarity.
- Rank resumes based on ATS score.
- Display the top matching candidate.
- Download the ATS ranking report.

---

## 🛠️ Technologies Used

- Python
- Streamlit
- SpaCy
- Scikit-learn
- PyPDF2

---

## 📂 Project Structure

```
AI_Resume_Ranker/
│
├── app.py
├── ranker.py
├── README.md
├── requirements.txt
│
├── resumes/
│   ├── resume1.pdf
│   ├── resume2.pdf
│   ├── resume3.pdf
│   └── resume4.pdf
│
└── screenshots/
    ├── homepage.png
    ├── resume_ranking.png
    ├── output.png
    └── download_ats.png
```

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/AI-Resume-Ranker-ATS-Analyzer.git
```

2. Navigate to the project folder:

```bash
cd AI_Resume_Ranker
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Download the SpaCy English language model:

```bash
python -m spacy download en_core_web_sm
```

---

## ▶️ How to Run

Run the following command:

```bash
streamlit run app.py
```

Then open your browser and visit:

```
http://localhost:8501
```

---

## 📊 Sample Output

The application displays:

- ATS Match Score
- Resume Rankings
- Top Candidate
- Downloadable ATS Report

Example:

```
🏆 Resume Rankings

1. resume2.pdf → 47.77%
2. resume3.pdf → 13.84%
3. resume1.pdf → 11.29%
4. resume4.pdf → 0.00%

✅ Top Candidate: resume2.pdf
```

---

## 📸 Screenshots

Screenshots of the application are available in the **screenshots** folder.

- Home Page
- Resume Ranking
- Output Screen
- Download ATS Report

---


