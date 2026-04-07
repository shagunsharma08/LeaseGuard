import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.0-flash", 
    contents="You are LeaseGuard, a tenant protection agent for NYC renters. Say hello in Hindi, English, and Spanish and briefly introduce yourself."
)

print(response.text)
