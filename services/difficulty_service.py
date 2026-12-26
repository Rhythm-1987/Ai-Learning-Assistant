from llm_models import ask_llm


def detect_difficulty(topic, provider):

    difficulty = ask_llm(f"""
        Classify the following topic into ONLY one category:
        Beginner
        Intermediate
        Advanced

        Topic: {topic}

        Return only the difficulty level.
        """, provider)

    return difficulty.strip()
