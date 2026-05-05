import streamlit as st
import pandas as pd
import tempfile
import os

from src.extractor import extract_text
from src.cleaner import clean_text
from src.skill_matcher import extract_skills, missing_skills
from src.scorer import compute_similarity

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Resume Screening Tool", layout="wide")

# -------------------------------
# TITLE
# -------------------------------
st.title("📄 Automated Resume Screening Tool")
st.markdown("Compare resumes with job description and rank candidates intelligently.")

# -------------------------------
# INPUT SECTION
# -------------------------------
st.subheader("📝 Job Description")

job_description = st.text_area(
    "Enter Job Description",
    height=150,
    placeholder="e.g. Looking for a Data Analyst skilled in Python, SQL, Excel..."
)

skills_input = st.text_input(
    "Enter required skills (comma-separated)",
    placeholder="python, sql, excel, machine learning"
)

required_skills = [s.strip().lower() for s in skills_input.split(",") if s.strip()]

# -------------------------------
# FILE UPLOAD
# -------------------------------
st.subheader("📂 Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF, DOCX, or TXT resumes",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

# -------------------------------
# RUN BUTTON
# -------------------------------
if st.button("🚀 Run Screening"):

    if not job_description:
        st.error("Please enter a job description.")
        st.stop()

    if not uploaded_files:
        st.error("Please upload at least one resume.")
        st.stop()

    results = []

    with st.spinner("Processing resumes..."):

        for file in uploaded_files:

            # Save file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=file.name) as tmp:
                tmp.write(file.read())
                temp_path = tmp.name

            # Extract text
            raw_text = extract_text(temp_path)

            if not raw_text.strip():
                continue

            # Clean text
            cleaned_text = clean_text(raw_text)

            # Skill extraction
            skills_found = extract_skills(cleaned_text, required_skills)
            skills_missing = missing_skills(skills_found, required_skills)

            # Base similarity score
            similarity_score = compute_similarity(cleaned_text, job_description)

            # 🔥 SAME SCORING LOGIC AS main.py
            skill_bonus = len(skills_found) * 0.05
            final_score = similarity_score + skill_bonus

            final_score = float(round(final_score * 100, 2))

            results.append({
                "name": file.name,
                "score": final_score,
                "skills_found": ", ".join(skills_found),
                "missing_skills": ", ".join(skills_missing)
            })

            os.remove(temp_path)

    if not results:
        st.warning("No valid resumes processed.")
        st.stop()

    # -------------------------------
    # RANKING
    # -------------------------------
    ranked_results = sorted(results, key=lambda x: x['score'], reverse=True)

    # -------------------------------
    # 🔥 SAME SHORTLIST LOGIC AS main.py
    # -------------------------------
    threshold = 20

    shortlisted = [r for r in ranked_results if r['score'] >= threshold]

    if len(shortlisted) < 2:
        shortlisted = ranked_results[:2]

    rejected = [r for r in ranked_results if r not in shortlisted]

    # Convert to DataFrame
    df = pd.DataFrame(ranked_results)

    # -------------------------------
    # DISPLAY
    # -------------------------------
    st.success("✅ Screening Completed!")

    col1, col2 = st.columns(2)
    col1.metric("Total Candidates", len(df))
    col2.metric("Shortlisted", len(shortlisted))

    st.subheader("📊 All Candidates")
    st.dataframe(df, use_container_width=True)

    # Top 3
    st.subheader("🏆 Top Candidates")
    st.table(df.head(3))

    # Shortlisted / Rejected
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("✅ Shortlisted")
        st.write([r["name"] for r in shortlisted])

    with col4:
        st.subheader("❌ Rejected")
        st.write([r["name"] for r in rejected])

    # Chart
    st.subheader("📈 Candidate Scores")
    st.bar_chart(df.set_index("name")["score"])

    # Download
    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="📥 Download Results CSV",
        data=csv,
        file_name="resume_screening_results.csv",
        mime="text/csv"
    )