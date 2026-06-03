from models.openai_model import ask_openai


def detect_difficulty(topic):

    difficulty = ask_openai(f"""
        Classify the following topic into ONLY one category:
        Beginner
        Intermediate
        Advanced

        Topic: {topic}

        Return only the difficulty level.
        """)

    return difficulty
