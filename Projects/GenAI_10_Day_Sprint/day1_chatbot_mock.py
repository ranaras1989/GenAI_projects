import os
from pathlib import Path
from dotenv import load_dotenv

# Load env settings

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=True)

#Prompt builder

def build_prompt(user_question):
    system_instruction = """
You are a helpful GenAI Mentor.
Explain in simple Hinglish.
Keep answers practical, beginner-friendly, and job-ready.
"""

    prompt = f"""
System Instruction:
{system_instruction}

User Question:
{user_question}

Answer:
"""
    
    return prompt

#--------------------
#3. Mock LLm
#-------------------

def call_mock_llm(prompt):
    prompt_lower = prompt.lower()

    if "llm" in prompt_lower:
        return """
LLM ka full form Large Language Model hota hai.

Simple meaning:
- Ye ek AI model hota hai jo text understand aur generate karta hai.
- Ye huge text data par trained hota hai.
- ChatGPT, coding assistant, summarizer jaise apps me use hota hai.
- GenAI app me LLM brain ki tarah kaam karta hai.
"""

    elif "rag" in prompt_lower:
        return """
RAG ka full form Retrieval-Augmented Generation hota hai.

Simple meaning:
- Pehle relevant documents/search results retrieve hote hain.
- Phir LLM un documents ke basis par answer generate karta hai.
- Isse hallucination kam hota hai.
- Example: company policy PDF se answer dena.
"""

    elif "prompt" in prompt_lower:
        return """
Prompt ka matlab hota hai model ko diya gaya instruction ya question.

Example:
'Explain LLM in 5 simple bullet points.'

Good prompt me usually hota hai:
- role
- task
- context
- output format
"""

    elif "api" in prompt_lower:
        return """
API ka matlab hota hai Application Programming Interface.

Simple meaning:
- API ek bridge hota hai.
- Tumhara Python code API ke through OpenAI/Gemini/Groq jaise model se baat karta hai.
- Input bhejte ho, response receive karte ho.
"""

    else:
        return """
Ye mock chatbot response hai.

Abhi real OpenAI API call disabled hai.
Lekin coding structure same hai:

user input -> prompt builder -> LLM call -> answer
"""


# -----------------------------
# 4. Chatbot loop
# -----------------------------

def run_chatbot():
    print("\n===== GenAI Mock Chatbot Started =====")
    print("Type your question. Type 'exit' to stop.\n")

    while True:
        user_question = input("You: ")

        if user_question.lower() in ["exit", "quit", "bye"]:
            print("Bot: Theek hai bhai, chatbot band kar rahe hain.")
            break

        prompt = build_prompt(user_question)
        answer = call_mock_llm(prompt)

        print("\nBot:", answer)
        print("-" * 50)


# -----------------------------
# 5. Program start
# -----------------------------

if __name__ == "__main__":
    run_chatbot()