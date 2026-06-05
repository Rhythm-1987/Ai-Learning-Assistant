from models.openai_model import ask_openai

def generate_roadmap(topic, content):
    roadmap = ask_openai(
        f"""
        Source : {content}
        Create a begineer friendly roadmap for {topic} using the source.
        Return:
        1.
        2.
        3.
        4.
        5.
        Only roadmap topics.
        """
    )
    return roadmap