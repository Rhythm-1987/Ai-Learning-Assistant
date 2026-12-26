from llm_models import ask_llm_json


def generate_quiz(topic, question_count, provider):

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
- Include answer field, copied exactly from one of the options
- Include explanation field
- Explanation must be 1 short sentence
- No markdown
- No code blocks
- Return ONLY JSON
"""

    return ask_llm_json(prompt, provider)
