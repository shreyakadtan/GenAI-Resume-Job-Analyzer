
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

SYSTEM_INSTRUCTION = """
You are a professional job description analyzer.

Rules:
1. Extract information only from the given job description.
2. Do not invent skills or qualifications.
3. Separate required skills from preferred skills.
4. Return valid JSON only.
"""

def analyze_job_description(jd_text):

    prompt = f"""
    Analyze the following job description.

    Job Description:
    {jd_text}

    Return a JSON object with these fields:

    {{
        "job_title": "Job title",
        "required_skills": ["Required technical skills"],
        "preferred_skills": ["Preferred skills"],
        "responsibilities": ["Main job responsibilities"],
        "qualifications": ["Required qualifications"]
    }}
    """

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL"),
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            response_mime_type="application/json",
            temperature=0.2
        )
    )

    analysis = json.loads(response.text)

    return analysis
