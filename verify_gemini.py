
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)

try:
    result = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Respond with: MindSpace Gemini connection successful."
    )

    if result.output_text:
        print("Gemini connection successful!")
        print("Response:", result.output_text)
    else:
        print("Gemini returned no text.")

except Exception as error:
    print("Gemini connection failed.")
    print("Error type:", type(error).__name__)
