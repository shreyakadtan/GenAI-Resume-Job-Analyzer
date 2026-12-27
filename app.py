
import streamlit as st

from modules.resume_parser import extract_resume_text
from modules.ai_analyzer import analyze_resume
from modules.jd_analyzer import analyze_job_description
from modules.skill_matcher import match_skills
from modules.interview_generator import generate_interview_questions


# Page configuration
st.set_page_config(
    page_title="GenAI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# Application title
st.title("📄 GenAI Resume & Job Description Assistant")

st.write(
    "Upload your resume and paste a job description "
    "to analyze your profile using Generative AI."
)


# Resume upload
uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)


# Job description input
jd_text = st.text_area(
    "Paste Job Description",
    height=250,
    placeholder="Paste the complete job description here..."
)


# Analyze button
if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not jd_text.strip():
        st.warning("Please paste a job description.")

    else:

        try:
            with st.spinner("AI is analyzing your resume..."):

                # Save uploaded PDF temporarily
                with open("temp_resume.pdf", "wb") as file:
                    file.write(uploaded_file.getvalue())

                # Extract resume text
                resume_text = extract_resume_text("temp_resume.pdf")

                if not resume_text.strip():
                    st.error("Could not extract text from this PDF.")
                    st.stop()

                # Analyze resume
                resume_analysis = analyze_resume(resume_text)

                # Analyze job description
                jd_analysis = analyze_job_description(jd_text)

                # Match skills
                result = match_skills(
                    resume_analysis,
                    jd_analysis
                )

                # Generate interview questions
                interview_result = generate_interview_questions(
                    resume_analysis,
                    jd_analysis
                )

            st.success("Analysis completed successfully!")

            # Resume Analysis
            st.header("📄 Resume Analysis")

            st.subheader("Candidate Name")
            st.write(resume_analysis["candidate_name"])

            st.subheader("Education")
            st.write(resume_analysis["education"])

            st.subheader("Technical Skills")
            st.write(resume_analysis["technical_skills"])

            st.subheader("Projects")
            st.write(resume_analysis["projects"])

            st.subheader("Experience")
            st.write(resume_analysis["experience"])

            st.subheader("Strengths")
            st.write(resume_analysis["strengths"])

            st.subheader("Improvement Suggestions")
            st.write(resume_analysis["improvement_suggestions"])


            # Job Description Analysis
            st.header("💼 Job Description Analysis")

            st.write("Job Title:", jd_analysis["job_title"])

            st.subheader("Required Skills")
            st.write(jd_analysis["required_skills"])

            st.subheader("Preferred Skills")
            st.write(jd_analysis["preferred_skills"])

            st.subheader("Responsibilities")
            st.write(jd_analysis["responsibilities"])

            st.subheader("Qualifications")
            st.write(jd_analysis["qualifications"])


            # Skill Matching Results
            st.header("📊 Resume vs Job Description")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Match Percentage",
                f'{result["match_percentage"]}%'
            )

            col2.metric(
                "Matched Skills",
                len(result["matched_skills"])
            )

            col3.metric(
                "Missing Skills",
                len(result["missing_skills"])
            )

            st.subheader("✅ Matched Skills")
            st.write(result["matched_skills"])

            st.subheader("❌ Missing Skills")
            st.write(result["missing_skills"])


            # Interview Questions
            st.header("🎯 AI-Generated Interview Questions")

            for item in interview_result["interview_questions"]:

                st.subheader(item["category"])
                st.write(item["question"])

                st.divider()


        except Exception as e:
            st.error(f"Something went wrong: {e}")
