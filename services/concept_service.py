from models.openai_model import ask_openai


def generate_concepts(topic):

    concepts = ask_openai(f"""
        List the 5 most important concepts related to: {topic}
        Return only bullet points.
        """
    )
    return concepts
