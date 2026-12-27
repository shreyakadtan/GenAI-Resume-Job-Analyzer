
from modules.resume_parser import extract_resume_text
from modules.ai_analyzer import analyze_resume
from modules.jd_analyzer import analyze_job_description
from modules.interview_generator import generate_interview_questions

resume_text = extract_resume_text("sample_resumes/resume.pdf")

resume_analysis = analyze_resume(resume_text)

jd_text = """
We are hiring a Data Analyst.

Required skills:
Python, SQL, Excel, Power BI and Data Visualization.

Responsibilities:
Analyze data, create dashboards and generate reports.
"""

jd_analysis = analyze_job_description(jd_text)

result = generate_interview_questions(
    resume_analysis,
    jd_analysis
)

print("\n========== INTERVIEW QUESTIONS ==========\n")

for item in result["interview_questions"]:
    print("Category:", item["category"])
    print("Question:", item["question"])
    print("-----------------------------")
