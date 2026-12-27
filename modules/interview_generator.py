
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_interview_questions(resume_analysis, jd_analysis):

    prompt = f"""
    You are an experienced technical interviewer.

    Candidate Resume Analysis:
    {json.dumps(resume_analysis)}

    Job Description Analysis:
    {json.dumps(jd_analysis)}

    Generate 10 relevant interview questions for this candidate.

    Include:
    1. Three questions about technical skills.
    2. Three questions about projects.
    3. Two questions about job responsibilities.
    4. Two general HR questions.

    Return valid JSON in this format:

    {{
        "interview_questions": [
            {{
                "category": "Technical",
                "question": "Question here"
            }}
        ]
    }}
    """

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL"),
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.4
        )
    )

    return json.loads(response.text)
