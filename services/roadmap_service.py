from llm_models import ask_llm

def generate_roadmap(topic, content, provider):
    roadmap = ask_llm(
        f"""
        Source : {content}
        Create a beginner friendly roadmap for {topic} using the source.
        Return:
        1.
        2.
        3.
        4.
        5.
        Only roadmap topics.
        """,
        provider,
    )
    return roadmap
