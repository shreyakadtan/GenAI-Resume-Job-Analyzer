
def match_skills(resume_analysis, jd_analysis):

    # Get skills from resume and job description
    resume_skills = resume_analysis["technical_skills"]
    required_skills = jd_analysis["required_skills"]

    # Convert skills to lowercase for comparison
    resume_skills = [skill.lower() for skill in resume_skills]
    required_skills = [skill.lower() for skill in required_skills]

    # Find matching skills
    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    # Calculate match percentage
    if len(required_skills) > 0:
        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100
    else:
        match_percentage = 0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }
