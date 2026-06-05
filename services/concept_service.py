from models.openai_model import ask_openai


def generate_concepts(topic, content):

    concepts = ask_openai(f"""
        You are an expert educator.
        Source Material : {content}
        List the 10 most important concepts related to: {topic} found from the source material.
        Return only bullet points.
        """
    )
    return concepts
