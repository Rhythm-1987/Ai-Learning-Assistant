import streamlit as st
from services.summary_service import generate_summary
from services.concept_service import generate_concepts
from services.difficulty_service import detect_difficulty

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
        with st.spinner("Generating report..."):
            summary = generate_summary(topic)
            concepts = generate_concepts(topic)
            difficulty = detect_difficulty(topic)
            col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Topic", topic)

        with col2:
            st.metric("Difficulty", difficulty)

        with col3:
            st.metric("Model", selected_model)

        with col4:
            st.metric("Questions", question_count)
            
        with st.expander("Summary"):
                st.write(summary)
        with st.expander("Key Concepts"):
                st.write(concepts)
