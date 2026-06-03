from models.openai_model import ask_openai


def generate_summary(topic):
    summary = ask_openai(topic)

    return summary