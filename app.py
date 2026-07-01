import streamlit as st
import spacy
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")

# Extract text from PDF
def extract_text(pdf_file):
    text = ""

    reader = PdfReader(pdf_file)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text

# SpaCy preprocessing
def preprocess_text(text):
    doc = nlp(text)

    tokens = [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop
        and not token.is_punct
    ]

    return " ".join(tokens)

# Streamlit UI
st.title("📄 AI Resume Ranker")

st.write("Upload your resumes and compare them with a job description.")

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)

job_description = st.text_area(
    "Paste Job Description Here"
)

if uploaded_files and job_description:

    results = []

    # Process job description only once
    processed_jd = preprocess_text(job_description)

    for file in uploaded_files:

        # Extract resume text
        resume_text = extract_text(file)

        # Preprocess resume text
        processed_resume = preprocess_text(resume_text)

        # TF-IDF + Cosine Similarity
        documents = [processed_resume, processed_jd]

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(documents)

        score = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )

        match_score = round(score[0][0] * 100, 2)

        results.append({
            "Resume": file.name,
            "ATS Score": match_score
        })

    # Sort resumes by ATS score
    results = sorted(
        results,
        key=lambda x: x["ATS Score"],
        reverse=True
    )

    # Display rankings
    st.subheader("🏆 Resume Rankings")

    for i, result in enumerate(results, start=1):
        st.write(
            f"{i}. {result['Resume']} → {result['ATS Score']}%"
        )

    # Display top candidate
    st.success(
        f"Top Candidate: {results[0]['Resume']}"
    )

    # Generate ATS Report
    report = "AI Resume Ranker Report\n\n"

    for i, result in enumerate(results, start=1):
        report += (
            f"{i}. {result['Resume']} - {result['ATS Score']}%\n"
        )

    report += (
        f"\nTop Candidate: {results[0]['Resume']}"
    )

    # Download button
    st.download_button(
        label="📥 Download ATS Report",
        data=report,
        file_name="ATS_Report.txt",
        mime="text/plain"
    )