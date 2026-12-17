import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# Load the API key from the .env file
load_dotenv()

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My AI Chatbot")
st.caption("Ask me anything. I'm here to help!")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error(
        "OpenAI API key not found. Create a .env file in this folder "
        "and add: OPENAI_API_KEY=your_api_key"
    )
    st.stop()

client = OpenAI(api_key=api_key)

# Keep the conversation while the app is running
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("Chat settings")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Your chat history is kept in this app session.")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get a new message from the user
user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.responses.create(
                    model="gpt-6.3-astra",
                    instructions=(
                        "You are a friendly, helpful AI assistant. "
                        "Give clear, accurate answers. Explain difficult "
                        "topics in simple language when appropriate."
                    ),
                    input=st.session_state.messages
                )

                answer = response.output_text
                if not answer:
                    answer = "I couldn't generate a text response. Please try again."

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as error:
                st.error(f"Something went wrong: {error}")
