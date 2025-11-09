import os
from pathlib import Path
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# ✅ Load environment variables from backend/.env
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

# ✅ Use the verified working Gemini model
GEMINI_MODEL = "gemini-2.5-flash"

# Debug check — verify API key loaded
api_key = os.getenv("GEMINI_API_KEY")
print("✅ GEMINI_API_KEY loaded:", "Found" if api_key else "❌ Not Found")

# Define expected output schema (for clarity)
quiz_schema = {
    "summary": "Short summary of the article.",
    "questions": [
        {
            "question": "Question text",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Correct option text"
        }
    ]
}

# Prompt template with escaped braces
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an educational assistant that creates quiz questions from Wikipedia text."),
    ("human",
     """Create 5-10 multiple-choice questions based on the following Wikipedia article.
Each question must have exactly 4 options and one correct answer.
Also, provide a short summary of the article.

Article Title: {title}

Article Text:
{article}

Return the result strictly in JSON format as follows:
{{
  "summary": "...",
  "questions": [
    {{
      "question": "...",
      "options": ["...", "...", "...", "..."],
      "answer": "..."
    }}
  ]
}}
""")
])

# Initialize JSON parser
parser = JsonOutputParser()

# ✅ Function to generate quiz content
def generate_quiz(title: str, article: str):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("❌ Gemini API key not found! Please set it in the .env file.")

    # Initialize Gemini model
    llm = ChatGoogleGenerativeAI(model=GEMINI_MODEL, api_key=api_key)

    # Combine prompt → model → parser
    chain = prompt_template | llm | parser

    # Execute chain safely
    try:
        print(f"🧠 Generating quiz for: {title} using model: {GEMINI_MODEL}")
        result = chain.invoke({
            "title": title,
            "article": article,
        })
        print("✅ Quiz generated successfully!")
        return result
    except Exception as e:
        print("❌ Error during quiz generation:", str(e))
        raise RuntimeError(f"Failed to generate quiz: {str(e)}")
