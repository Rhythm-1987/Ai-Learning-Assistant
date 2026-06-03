from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def ask_openai(topic):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"Give me one interesting fact about {topic}"
    )

    return response.output_text