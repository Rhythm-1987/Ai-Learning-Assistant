"""Routes a prompt to the provider picked in the sidebar."""

import json

from models.huggingface_model import ask_huggingface
from models.openai_model import ask_openai

PROVIDERS = {"OpenAI": ask_openai, "Hugging Face": ask_huggingface}


def ask_llm(prompt, provider):
    return PROVIDERS[provider](prompt)


def ask_llm_json(prompt, provider):
    """Ask for a JSON list. Models sometimes wrap it in prose or a code fence,
    so parse only the part between the outermost brackets."""
    text = ask_llm(prompt, provider)
    start, end = text.find("["), text.rfind("]")
    if start == -1 or end < start:
        raise ValueError("The model did not return a JSON list.")
    return json.loads(text[start : end + 1])
