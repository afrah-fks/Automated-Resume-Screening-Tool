import os
import pandas as pd

from src.extractor import extract_text
from src.cleaner import clean_text
from src.skill_matcher import extract_skills, missing_skills
from src.scorer import compute_similarity


# -------------------------------
# 🔹 JOB DESCRIPTION
# -------------------------------
job_description = """
We are looking for a Data Analyst skilled in Python, SQL, Excel, and Machine Learning.
"""

# -------------------------------
# 🔹 REQUIRED SKILLS
# -------------------------------
required_skills = ["python", "sql", "excel", "machine learning"]

# -------------------------------
# 🔹 RESUME FOLDER
# -------------------------------
RESUME_FOLDER = "resumes"

results = []

print("\n🔍 Starting Resume Screening...\n")

# -------------------------------
# 🔹 PROCESS EACH RESUME
# -------------------------------
for file in os.listdir(RESUME_FOLDER):
    file_path = os.path.join(RESUME_FOLDER, file)

    print(f"Processing: {file}")

    # Extract text
    raw_text = extract_text(file_path)

    if not raw_text.strip():
        print(f"⚠️ Skipped (empty or unreadable): {file}")
        continue

    # Clean text
    cleaned_text = clean_text(raw_text)

    # Skill extraction
    skills_found = extract_skills(cleaned_text, required_skills)
    skills_missing = missing_skills(skills_found, required_skills)

    # Base similarity score
    similarity_score = compute_similarity(cleaned_text, job_description)

    # -------------------------------
    # 🔥 IMPROVED SCORING LOGIC
    # -------------------------------
    skill_bonus = len(skills_found) * 0.05   # each skill adds 5%
    final_score = similarity_score + skill_bonus

    # Convert to percentage
    final_score = float(round(final_score * 100, 2))

    results.append({
        "name": file,
        "score": final_score,
        "skills_found": ", ".join(skills_found),
        "missing_skills": ", ".join(skills_missing)
    })


# -------------------------------
# ❌ NO VALID RESUMES
# -------------------------------
if not results:
    print("❌ No valid resumes processed.")
    exit()


# -------------------------------
# 🔹 RANKING
# -------------------------------
ranked_results = sorted(results, key=lambda x: x['score'], reverse=True)


# -------------------------------
# 🔥 SMART SHORTLIST LOGIC
# -------------------------------
threshold = 20  # realistic threshold

shortlisted = [r for r in ranked_results if r['score'] >= threshold]

# Ensure at least top 2 candidates are shortlisted
if len(shortlisted) < 2:
    shortlisted = ranked_results[:2]

rejected = [r for r in ranked_results if r not in shortlisted]


# -------------------------------
# 🔹 SAVE OUTPUT
# -------------------------------
os.makedirs("outputs", exist_ok=True)
df = pd.DataFrame(ranked_results)
df.to_csv("outputs/results.csv", index=False)


# -------------------------------
# 🔹 DISPLAY RESULTS
# -------------------------------
print("\n📊 --- Ranked Candidates ---")
for r in ranked_results:
    print(r)

print("\n✅ --- Shortlisted Candidates ---")
for r in shortlisted:
    print(f"{r['name']} ({r['score']}%)")

print("\n❌ --- Rejected Candidates ---")
for r in rejected:
    print(f"{r['name']} ({r['score']}%)")

print("\n📁 Results saved to: outputs/results.csv")