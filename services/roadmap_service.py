from models.openai_model import ask_openai

def generate_roadmap(topic):
    roadmap = ask_openai(
        f"""
        Create a begineer friendly roadmap for {topic}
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