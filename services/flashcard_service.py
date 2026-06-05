import json
from models.openai_model import ask_openai

def generate_flashcards(topic, content):
    prompt = f"""
        Source Material: {content}

        Create 10 Flashcards for {topic}, Using the Source Material
        Return only JSON file. 
        Example:
        [
            {{
                "question" : "What is AI?"
                "answer" : "Artificial Inteligence"
            }}        
        ]
        Rules:
        -Exactly 10 flashcards.
        -Inlcude question field.
        -Include answer field
        -No markdown
        -No codeblocks
        -Return only JSON files
    """

    response = ask_openai(prompt)

    return json.loads(response)