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
            "A programming language",
            "Artificial Intelligence",
            "A database",
            "A web browser"
        ],
        "answer": "Artificial Intelligence"
    }}
]

Rules:
- Exactly 4 options per question
- No explanations
- No markdown
- No code blocks
- Return ONLY JSON
"""

    response = ask_openai(prompt)

    return json.loads(response)