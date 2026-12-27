
from modules.resume_parser import extract_resume_text
from modules.ai_analyzer import analyze_resume
from modules.jd_analyzer import analyze_job_description
from modules.skill_matcher import match_skills

# Extract resume text
resume_text = extract_resume_text("sample_resumes/resume.pdf")

# Analyze resume
resume_analysis = analyze_resume(resume_text)

# Sample job description
jd_text = """
We are hiring a Data Analyst.

Requirements:
- Python
- SQL
- Excel
- Power BI
- Data visualization
- Data cleaning
- Data analysis
"""

# Analyze job description
jd_analysis = analyze_job_description(jd_text)

# Compare skills
result = match_skills(resume_analysis, jd_analysis)

print("\n========== SKILL MATCHING RESULT ==========\n")

print("Matched Skills:")
print(result["matched_skills"])

print("\nMissing Skills:")
print(result["missing_skills"])

print("\nResume Match Percentage:")
print(str(result["match_percentage"]) + "%")
