from models.openai_model import ask_openai


def generate_projects(topic, content):

    prompt = f"""
    Source Material: {content}

    Suggest project ideas for learning {topic}, using the source material.

    Give:

    Beginner:
    - 2 projects

    Intermediate:
    - 2 projects

    Advanced:
    - 2 projects

    Keep descriptions short.
    """

    projects = ask_openai(prompt)

    return projects