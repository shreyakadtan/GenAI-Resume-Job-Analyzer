
from modules.resume_parser import extract_resume_text
from modules.ai_analyzer import analyze_resume

# Step 1: Extract resume text
pdf_path = "sample_resumes/resume.pdf"

resume_text = extract_resume_text(pdf_path)

# Step 2: Analyze resume using Gemini
analysis = analyze_resume(resume_text)

# Step 3: Display AI analysis

print("\n========== AI RESUME ANALYSIS ==========\n")

print("Candidate Name:")
print(analysis["candidate_name"])

print("\nEducation:")
print(analysis["education"])

print("\nTechnical Skills:")
print(analysis["technical_skills"])

print("\nProjects:")
print(analysis["projects"])

print("\nExperience:")
print(analysis["experience"])

print("\nStrengths:")
print(analysis["strengths"])

print("\nImprovement Suggestions:")
print(analysis["improvement_suggestions"])
