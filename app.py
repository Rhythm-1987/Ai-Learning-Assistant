import streamlit as st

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
        st.success("Topic received.")
        st.write(f"Topic: {topic}")
        st.write(f"Model: {selected_model}")
        st.write(f"Number Of Questions: {question_count}")
