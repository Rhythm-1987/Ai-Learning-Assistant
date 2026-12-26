import streamlit as st
from llm_models import PROVIDERS
from services.summary_service import generate_summary
from services.concept_service import generate_concepts
from services.difficulty_service import detect_difficulty
from services.quiz_service import generate_quiz
from services.roadmap_service import generate_roadmap
from services.flashcard_service import generate_flashcards
from services.project_service import generate_projects
from scraper import scrape_topic

# Quiz error solve
if "generated" not in st.session_state:
    st.session_state.generated = False
if "roadmap" not in st.session_state:
    st.session_state.roadmap = ""
if "flashcards" not in st.session_state:
    st.session_state.flashcards = []
if "projects" not in st.session_state:
    st.session_state.projects = ""

# Title for the page (header)

st.set_page_config(page_title="Learning_Assistant", layout="wide")

# Left Hand Side Bar

st.sidebar.title("Configurations")

selected_model = st.sidebar.selectbox(
    "Select Model To Use: ", list(PROVIDERS)
)

question_count = st.sidebar.selectbox("Number Of Questions In Quiz: ", [5, 10, 15, 20])

# Hero Section

st.title("AI Learning Assistant")

topic = st.text_input("Enter The Topic: ")

generate_button = st.button("Generate")
if generate_button:

    if not topic.strip():
        st.error("Enter a topic first!")

    else:
        try:
            with st.spinner("Generating report..."):
                content = scrape_topic(topic)
                report = {
                    "topic": topic,
                    "model": selected_model,
                    "from_wikipedia": bool(content),
                    "summary": generate_summary(topic, content, selected_model),
                    "concepts": generate_concepts(topic, content, selected_model),
                    "difficulty": detect_difficulty(topic, selected_model),
                    "quiz": generate_quiz(topic, question_count, selected_model),
                    "roadmap": generate_roadmap(topic, content, selected_model),
                    "flashcards": generate_flashcards(topic, content, selected_model),
                    "projects": generate_projects(topic, content, selected_model),
                }
        except Exception as error:
            st.error(f"Could not generate the report: {error}")
        else:
            # Save only a complete report, and drop the last quiz's answers.
            for key in [k for k in st.session_state if str(k).startswith("quiz_")]:
                del st.session_state[key]
            st.session_state.update(report, generated=True)


if st.session_state.generated:

    if not st.session_state.from_wikipedia:
        st.warning("No Wikipedia article matched this topic, so the report relies on the model alone.")

    summary = st.session_state.summary
    concepts = st.session_state.concepts
    difficulty = st.session_state.difficulty
    quiz = st.session_state.quiz
    roadmap = st.session_state.roadmap
    flashcards = st.session_state.flashcards
    projects = st.session_state.projects

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Topic", st.session_state.topic)

    with col2:
        st.metric("Difficulty", difficulty)

    with col3:
        st.metric("Model", st.session_state.model)

    with col4:
        st.metric("Quiz", f"{len(quiz)} Qs")

    with st.expander("Summary"):
        st.write(summary)

    with st.expander("Key Concepts"):
        st.write(concepts)

    with st.expander("Roadmap"):
        st.write(roadmap)

    with st.expander("Project Ideas"):
        st.write(projects)

    with st.expander("FlashCards"):
        for i, card in enumerate(flashcards):
            st.markdown(
                f"""
                    **Q{i+1}. {card['question']}**

                    Answer:
                    {card['answer']}
                """
            )
            st.divider()

    with st.expander(f"Quiz ({len(quiz)} Questions)"):

        user_answers = []

        for i, q in enumerate(quiz):

            answer = st.radio(q["question"], q["options"], index=None, key=f"quiz_{i}")

            user_answers.append(answer)

        if st.button("Submit Quiz"):

            score = 0

            for i, q in enumerate(quiz):

                if user_answers[i] == q["answer"]:
                    score += 1
                    st.success(f"Question {i+1}: Correct!")
                else:
                    st.error(f"Question {i+1}: Incorrect")

                st.write(f"✅ Correct Answer: {q['answer']}")
                st.info(q["explanation"])

                st.divider()

            percentage = round((score / len(quiz)) * 100)

            st.success(
                f"Final Score: {score}/{len(quiz)} ({percentage}%)"
            )
