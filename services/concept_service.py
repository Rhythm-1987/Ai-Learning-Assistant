from llm_models import ask_llm


def generate_concepts(topic, content, provider):

    concepts = ask_llm(f"""
        You are an expert educator.
        Source Material : {content}
        List the 10 most important concepts related to: {topic} found from the source material.
        Return only bullet points.
        """, provider)
    return concepts
