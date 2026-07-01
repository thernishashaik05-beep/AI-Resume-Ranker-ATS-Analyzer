from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

def extract_text(pdf_file):
    text = ""

    reader = PdfReader(pdf_file)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


job_description = """
Looking for a Python Developer with knowledge of Python,
SQL, Machine Learning, Data Analysis, Pandas and HTML.
"""

results = []

for file in os.listdir("resumes"):

    if file.endswith(".pdf"):

        resume_path = os.path.join("resumes", file)

        resume_text = extract_text(resume_path)

        documents = [resume_text, job_description]

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(documents)

        score = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )

        results.append(
            (file, round(score[0][0] * 100, 2))
        )

results.sort(
    key=lambda x: x[1],
    reverse=True
)

print("\nResume Rankings\n")

for rank, (file, score) in enumerate(results, start=1):
    print(f"{rank}. {file} --> {score}%")