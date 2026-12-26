from llm_models import ask_llm
from prompts import SUMMARY_PROMPT

def generate_summary(topic, content, provider):

    prompt = SUMMARY_PROMPT.format(
        topic = topic,
        content = content
    )

    summary = ask_llm(prompt, provider)

    return summary
