Automated Resume Screening Tool

An intelligent Resume Screening System built using Python & NLP that analyzes resumes, compares them with job descriptions, ranks candidates, and identifies skill gaps. This project simulates a basic Applicant Tracking System (ATS) used by recruiters.

 Project Overview

This project automates the resume evaluation process by:

Extracting text from resumes (PDF, DOCX, TXT)
Cleaning and preprocessing textual data
Identifying relevant skills from resumes
Comparing resumes with job descriptions using TF-IDF + Cosine Similarity
Ranking candidates based on relevance
Highlighting missing skills
Shortlisting candidates using a smart threshold-based approach

It also includes an interactive Streamlit dashboard for real-time resume screening.

 Key Features
 Resume parsing (PDF, DOCX, TXT)
 Text preprocessing (stopword removal, cleaning)
 Skill extraction & keyword matching
 TF-IDF vectorization
 Cosine similarity scoring
 Candidate ranking
 Smart shortlisting logic (threshold + fallback)
 Missing skill detection
 Interactive dashboard (Streamlit)
 Export results as CSV


Tech Stack

Python
Pandas, NumPy
Scikit-learn (TF-IDF, Cosine Similarity)
pdfplumber, python-docx
NLTK
Streamlit


 Project Structure
Automated-Resume-Screening-Tool/
│
├── resumes/              # Sample resumes (PDF/DOCX/TXT)
├── data/                 # Job description / skill files (optional)
├── src/                  # Core modules
│   ├── extractor.py
│   ├── cleaner.py
│   ├── skill_matcher.py
│   ├── scorer.py
│   └── ranker.py
│
├── outputs/              # Generated results (CSV)
├── images/               # Screenshots for README
├── docs/                 # Project documentation (optional)
│
├── app.py                # Streamlit UI
├── main.py               # Backend pipeline
├── requirements.txt
├── README.md
└── .gitignore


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

Shortlisting Logic
Candidates with score ≥ 20% are shortlisted
If fewer than 2 candidates meet the threshold → Top 2 are selected

This ensures realistic and non-empty shortlists.

Use Case

This tool helps:

Recruiters screen resumes faster
Identify top candidates
Reduce manual effort in hiring
