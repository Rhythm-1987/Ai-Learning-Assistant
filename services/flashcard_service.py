from llm_models import ask_llm_json

def generate_flashcards(topic, content, provider):
    prompt = f"""
        Source Material: {content}

        Create 10 Flashcards for {topic}, Using the Source Material
        Return only a JSON list.
        Example:
        [
            {{
                "question" : "What is AI?",
                "answer" : "Artificial Intelligence"
            }}        
        ]
        Rules:
        -Exactly 10 flashcards.
        -Include question field.
        -Include answer field
        -No markdown
        -No codeblocks
        -Return only JSON
    """

    return ask_llm_json(prompt, provider)
