
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# System instruction
SYSTEM_INSTRUCTION = """
You are a professional AI resume analyzer.

Analyze the candidate's resume carefully.

Rules:
1. Extract only information present in the resume.
2. Never invent skills, qualifications or experience.
3. If information is missing, return an empty value.
4. Give practical resume improvement suggestions.
5. Return the result in valid JSON format.
"""

def analyze_resume(resume_text):

    prompt = f"""
    Analyze the following resume.

    Resume:
    {resume_text}

    Return a JSON object with these fields:

    {{
        "candidate_name": "Name of candidate",
        "education": ["Education details"],
        "technical_skills": ["Skills"],
        "projects": ["Project names and details"],
        "experience": ["Internship or work experience"],
        "strengths": ["Candidate strengths supported by resume"],
        "improvement_suggestions": ["Suggestions"]
    }}
    """

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "GEMINI_MODEL"),
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            response_mime_type="application/json",
            temperature=0.2
        )
    )

    # Convert JSON response into Python dictionary
    analysis = json.loads(response.text)

    return analysis
