from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_openai(topic):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
                You are an expert educator.
                Provide a clear and beginner-friendly summary of: {topic}

                Include:
                - Overview
                - Importance
                - Real-world applications

                Keep it concise.
                """,
    )

    return response.output_text
