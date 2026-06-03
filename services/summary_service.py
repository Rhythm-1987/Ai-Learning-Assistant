from models.openai_model import ask_openai


def generate_summary(topic):
    summary = ask_openai(f"""
    You are an expert educator.
    Provide a clear and beginner-friendly summary of: {topic}
    Include:
    - Overview
    - Importance
    - Real-world applications

    Keep it concise.
    """)

    return summary
