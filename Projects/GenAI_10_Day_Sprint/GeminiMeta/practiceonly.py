import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model = "gemini-2.5-flash",
    contents= "Explain transformers in simple language in 2-3 lines for making notes"
)

print("==== Response from Gemini====")
print(response.text)
print("\nerror removed..enjoy the first mini test for Gen AI")