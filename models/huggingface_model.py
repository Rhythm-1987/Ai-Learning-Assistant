import os

from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()


def ask_huggingface(prompt):
    api_key = os.getenv("HUGGINGFACEHUB_API_KEY")
    if not api_key:
        raise RuntimeError("HUGGINGFACEHUB_API_KEY is missing. Add it to your .env file.")

    response = InferenceClient(api_key=api_key).chat_completion(
        model=os.getenv("HUGGINGFACE_MODEL", "openai/gpt-oss-20b"),
        messages=[{"role": "user", "content": prompt}],
        max_tokens=8000,
    )
    return response.choices[0].message.content
