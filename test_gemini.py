
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect with Gemini
client = genai.Client(api_key=api_key)

# Send prompt to AI
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain what Generative AI is in simple words."
)

# Display AI response
print(response.text)
