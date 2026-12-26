# AI Learning Assistant

A Streamlit app that turns any topic into a short study pack. Enter a topic, and it reads the opening of the matching Wikipedia article and asks a language model to build learning material from it.

## Features

- **Summary** covering the overview, importance and real-world applications
- **Key concepts** and a five-step **learning roadmap**
- **Difficulty rating**: Beginner, Intermediate or Advanced
- **Project ideas** for each level
- **Ten flashcards**
- **Quiz** of 5, 10, 15 or 20 questions, with scoring and explanations
- **Choice of provider**: OpenAI or Hugging Face

If Wikipedia has no article for the topic, the app says so and relies on the model alone.

## Getting started

You need Python 3.11 or newer, and an API key from [OpenAI](https://platform.openai.com/api-keys) or [Hugging Face](https://huggingface.co/settings/tokens).

```bash
git clone https://github.com/Rhythm-1987/Ai-Learning-Assistant.git
cd Ai-Learning-Assistant

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key:

| Variable | Needed for | Default |
|---|---|---|
| `OPENAI_API_KEY` | OpenAI | – |
| `HUGGINGFACEHUB_API_KEY` | Hugging Face | – |
| `OPENAI_MODEL` | optional | `gpt-4.1-mini` |
| `HUGGINGFACE_MODEL` | optional | `openai/gpt-oss-20b` |

Then start the app:

```bash
streamlit run app.py
```

Each report makes seven model calls, which are billed to your own API account.

## How it works

```
topic → scraper.py (Wikipedia) → services/ (one prompt per section) → llm_models.py → OpenAI or Hugging Face
```

| Path | Purpose |
|---|---|
| `app.py` | Streamlit interface and quiz scoring |
| `scraper.py` | Fetches the article's opening paragraphs |
| `services/` | One file per section of the report |
| `llm_models.py` | Sends prompts to the chosen provider and reads JSON replies |
| `models/` | OpenAI and Hugging Face clients |
| `tests/` | Runs the app with the model and Wikipedia faked |

## Tests

```bash
pip install pytest
pytest
```

The tests need no API keys.

## Limitations

- The quiz and difficulty rating come from the model's own knowledge, not the Wikipedia text.
- AI-generated content can be wrong, so check important facts.

## Built with

Python, Streamlit, OpenAI API, Hugging Face Inference, Requests, Beautiful Soup

## Author

[Rhythm Bhojani](https://github.com/Rhythm-1987)
