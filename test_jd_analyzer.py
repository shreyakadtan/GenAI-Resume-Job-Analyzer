
from modules.jd_analyzer import analyze_job_description

jd_text = """
We are hiring a Data Analyst.

Requirements:
- Strong knowledge of Python and SQL.
- Experience with Excel and Power BI.
- Knowledge of data visualization.
- Understanding of data cleaning and analysis.

Responsibilities:
- Analyze business data.
- Create dashboards and reports.
- Identify trends and patterns.
- Present insights to the team.

Qualification:
Bachelor's degree in Computer Engineering or related field.
"""

analysis = analyze_job_description(jd_text)

print("\n========== JOB DESCRIPTION ANALYSIS ==========\n")

print("Job Title:")
print(analysis["job_title"])

print("\nRequired Skills:")
print(analysis["required_skills"])

print("\nPreferred Skills:")
print(analysis["preferred_skills"])

print("\nResponsibilities:")
print(analysis["responsibilities"])

print("\nQualifications:")
print(analysis["qualifications"])
