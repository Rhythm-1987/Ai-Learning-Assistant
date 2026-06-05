import streamlit as st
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
    "Select Model To Use: ", ["OpenAI", "Hugging Face", "Mixed"]
)

question_count = st.sidebar.selectbox("Number Of Questions In Quiz: ", [5, 10, 15, 20])

# Hero Section

st.title("AI Learning Assistant")

topic = st.text_input("Enter The Topic: ")

generate_button = st.button("Generate")
if generate_button:

    if topic == "":
        st.error("Enter a topic first!")

    else:
        st.session_state.generated = True
        st.session_state.topic = topic
        st.session_state.question_count = question_count

        with st.spinner("Generating report..."):
            content = scrape_topic(topic)
            st.session_state.content = content

            st.session_state.summary = generate_summary(topic, st.session_state.content)
            st.session_state.concepts = generate_concepts(topic, st.session_state.content)
            st.session_state.difficulty = detect_difficulty(topic)
            st.session_state.quiz = generate_quiz(topic, question_count)
            st.session_state.roadmap = generate_roadmap(topic, st.session_state.content)
            st.session_state.flashcards = generate_flashcards(topic, st.session_state.content)
            st.session_state.projects = generate_projects(topic, st.session_state.content)


if st.session_state.generated:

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
        st.metric("Model", selected_model)

    with col4:
        st.metric("Quiz", f"{st.session_state.question_count} Qs")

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
                    **Q{i+1}, {card['question']}**

                    Answer:
                    {card['answer']}
                """
            )
            st.divider()

    with st.expander(f"Quiz ({st.session_state.question_count} Questions)"):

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