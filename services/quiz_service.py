from models.openai_model import ask_openai
import json


def generate_quiz(topic, question_count):

    prompt = f"""
Create {question_count} multiple choice questions about {topic}.

Return ONLY valid JSON.

Example:

[
  {{
    "question": "What is AI?",
    "options": [
      "Programming Language",
      "Artificial Intelligence",
      "Database",
      "Web Browser"
    ],
    "answer": "Artificial Intelligence",
    "explanation": "AI stands for Artificial Intelligence."
  }}
]

Rules:
- Exactly 4 options per question
- Include answer field
- Include explanation field
- Explanation must be 1 short sentence
- No markdown
- No code blocks
- Return ONLY JSON
"""

    response = ask_openai(prompt)

    return json.loads(response)