from llm_models import ask_llm


def generate_projects(topic, content, provider):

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

    projects = ask_llm(prompt, provider)

    return projects
