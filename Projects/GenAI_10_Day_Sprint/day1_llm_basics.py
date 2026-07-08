import os
from pathlib import Path
from dotenv import load_dotenv


# -----------------------------
# 1. Load environment variables
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=True)


# -----------------------------
# 2. Prompt builder
# -----------------------------

def build_prompt(user_question):
    """
    Ye function user ke question ko proper LLM prompt me convert karta hai.
    Real GenAI apps me prompt engineering yahin hoti hai.
    """

    system_instruction = """
You are a helpful GenAI mentor.
Explain concepts in simple Hinglish.
Keep answers practical, beginner-friendly, and job-ready.
"""

    final_prompt = f"""
System Instruction:
{system_instruction}

User Question:
{user_question}

Answer:
"""

    return final_prompt


# -----------------------------
# 3. Mock LLM function
# -----------------------------

def call_mock_llm(prompt):
    """
    Ye fake LLM response hai.
    OpenAI API payment ke bina hum coding flow practice kar rahe hain.
    """

    if "LLM" in prompt or "llm" in prompt:
        return """
LLM ka simple explanation:

1. LLM ka full form Large Language Model hota hai.
2. Ye bahut saare text data par trained hota hai.
3. Ye human-like text understand aur generate kar sakta hai.
4. Ye chatbot, summarizer, coding assistant, RAG app, aur AI agent me use hota hai.
5. GenAI application me LLM usually brain ki tarah kaam karta hai.
"""

    return """
Mock response:

Main abhi real OpenAI API call nahi kar raha.
Ye local mock response hai taaki hum GenAI coding structure practice kar sakein.
"""


# -----------------------------
# 4. Real LLM placeholder
# -----------------------------

def call_real_llm(prompt):
    """
    Ye function baad me real OpenAI API call karega.
    Abhi payment nahi hai, isliye isko intentionally block rakha hai.
    """

    return """
Real API call abhi disabled hai.
Payment/credits add karne ke baad yahan OpenAI API code lagayenge.
"""


# -----------------------------
# 5. Main generate function
# -----------------------------

def generate_answer(user_question):
    """
    Complete GenAI flow:
    user question -> prompt -> LLM call -> answer
    """

    use_mock = os.getenv("USE_MOCK", "true").lower() == "true"

    prompt = build_prompt(user_question)

    print("\n===== FINAL PROMPT SENT TO LLM =====\n")
    print(prompt)

    if use_mock:
        answer = call_mock_llm(prompt)
    else:
        answer = call_real_llm(prompt)

    return answer


# -----------------------------
# 6. Program start point
# -----------------------------

def main():
    user_question = "LLM kya hota hai? 5 simple bullet points me explain karo."

    answer = generate_answer(user_question)

    print("\n===== LLM ANSWER =====\n")
    print(answer)


if __name__ == "__main__":
    main() 