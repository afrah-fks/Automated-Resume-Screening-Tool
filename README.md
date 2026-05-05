Automated Resume Screening Tool

An intelligent Resume Screening System built using Python & NLP that analyzes resumes, compares them with job descriptions, ranks candidates, and identifies skill gaps. This project simulates a basic Applicant Tracking System (ATS) used by recruiters.

 Project Overview

This project automates the resume evaluation process by:

1.Extracting text from resumes (PDF, DOCX, TXT)
2.Cleaning and preprocessing textual data
3.Identifying relevant skills from resumes
4.Comparing resumes with job descriptions using TF-IDF + Cosine Similarity
5.Ranking candidates based on relevance
6.Highlighting missing skills
7.Shortlisting candidates using a smart threshold-based approach

It also includes an interactive Streamlit dashboard for real-time resume screening.

 Key Features
1. Resume parsing (PDF, DOCX, TXT)
2. Text preprocessing (stopword removal, cleaning)
3. Skill extraction & keyword matching
4. TF-IDF vectorization
5. Cosine similarity scoring
6. Candidate ranking
7. Smart shortlisting logic (threshold + fallback)
8. Missing skill detection
9. Interactive dashboard (Streamlit)
10. Export results as CSV


Tech Stack

Python
Pandas, NumPy
Scikit-learn (TF-IDF, Cosine Similarity)
pdfplumber, python-docx
NLTK
Streamlit




⚙️ Installation
1️⃣ Clone the repository

cd Automated Resume Screening Tool

2️⃣ Create virtual environment

python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies

pip install -r requirements.txt

4️⃣ Download NLTK data

import nltk
nltk.download('stopwords')

▶️ How to Run

🔹 Run Backend (CLI)
python main.py
🔹 Run Streamlit App
streamlit run app.py


Screenshots

![Dashboard](images/dashboard.png)
![Results](images/results_table.png)
![Chart](images/chart.png)
![Shortlist](images/shortlist.png)
![Terminal](images/terminal_output.png)

How It Works


Upload resumes

Enter job description & required skills

Text is extracted and cleaned

Skills are identified using keyword matching

TF-IDF converts text into vectors

Cosine similarity computes match score

Skill bonus improves scoring accuracy

Candidates are ranked and shortlisted

Shortlisting Logic:

Candidates with score ≥ 20% are shortlisted

If fewer than 2 candidates meet the threshold → Top 2 are selected

This ensures realistic and non-empty shortlists.

Use Case

This tool helps:

Recruiters screen resumes faster

Identify top candidates

Reduce manual effort in hiring
