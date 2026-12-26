"""Runs the whole app with the model and Wikipedia faked, so no keys are needed."""

import json
import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import llm_models
import scraper

QUIZ = [
    {"question": f"Q{i}", "options": ["a", "b", "c", "d"], "answer": "b", "explanation": "x"}
    for i in range(5)
]
CARDS = [{"question": "front", "answer": "back"}]


def fake_model(prompt):
    if "multiple choice" in prompt:
        return "```json\n" + json.dumps(QUIZ) + "\n```"
    if "Flashcards" in prompt:
        return json.dumps(CARDS)
    return "Beginner"


def run(monkeypatch, model=fake_model, status=200, provider="OpenAI"):
    class Page:
        status_code = status
        text = "<p>Some article text.</p>"

        def raise_for_status(self):
            pass

    monkeypatch.setattr(scraper.requests, "get", lambda *a, **k: Page())
    monkeypatch.setitem(llm_models.PROVIDERS, provider, model)
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    app.sidebar.selectbox[0].select(provider)
    app.text_input[0].set_value("Machine learning")
    return app.button[0].click().run()


@pytest.mark.parametrize("provider", ["OpenAI", "Hugging Face"])
def test_report_and_quiz_score(monkeypatch, provider):
    app = run(monkeypatch, provider=provider)
    assert not app.exception and not app.error and not app.warning
    assert [m.value for m in app.metric] == ["Machine learning", "Beginner", provider, "5 Qs"]

    for i, radio in enumerate(app.radio):
        radio.set_value("b" if i < 4 else "a")
    app.button[1].click().run()
    assert not app.exception
    assert any("4/5 (80%)" in s.value for s in app.success)


def test_model_failure_shows_message(monkeypatch):
    def broken(prompt):
        raise RuntimeError("OPENAI_API_KEY is missing.")

    app = run(monkeypatch, model=broken)
    assert not app.exception
    assert "OPENAI_API_KEY" in app.error[0].value


def test_missing_article_warns(monkeypatch):
    app = run(monkeypatch, status=404)
    assert not app.exception
    assert "No Wikipedia article" in app.warning[0].value


def test_json_errors_are_clear(monkeypatch):
    monkeypatch.setitem(llm_models.PROVIDERS, "OpenAI", lambda p: "sorry, no")
    with pytest.raises(ValueError):
        llm_models.ask_llm_json("x", "OpenAI")
