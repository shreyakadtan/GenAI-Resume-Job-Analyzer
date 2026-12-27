
from modules.resume_parser import extract_resume_text

# Give the path of your resume
pdf_path = "sample_resumes/resume.pdf"

# Extract text
resume_text = extract_resume_text(pdf_path)

# Display extracted text
print("RESUME CONTENT:")
print("-------------------------")
print(resume_text)
