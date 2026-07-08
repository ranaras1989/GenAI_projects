import os
from google import genai
from dotenv import load_dotenv

# Step 1: API key load karo
load_dotenv()

# Step 2: Naya client banao - ye naya tarika hai
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Step 3: Naya model name use karo
response = client.models.generate_content(
    model="gemini-2.5-flash",  # ye latest model hai
    contents="Explain Transformers like I'm 5 years old, in 3 lines"
)

# Step 4: Output dekho
print("=== Gemini 2.5 Flash ka Jawab ===")
print(response.text)
print("\n=== Bhai error gaya, GenAI chalu 🔥 ===")
