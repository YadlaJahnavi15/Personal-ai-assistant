import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Check API key
if not api_key:
    st.error("GROQ_API_KEY not found. Please check your .env file.")
    st.stop()

# Configure Groq
client = Groq(api_key=api_key)

# Page configuration
st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖"
)

# Initialize chat history BEFORE accessing it
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful personal AI assistant. Give clear and simple answers."
        }
    ]

# App title
st.title("🤖 Personal AI Assistant")
st.write("Your personal AI chatbot powered by Groq!")

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful personal AI assistant. Give clear and simple answers."
            }
        ]
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=st.session_state.messages,
                    temperature=0.7,
                    max_tokens=1024
                )

                reply = response.choices[0].message.content

                st.markdown(reply)

                # Save assistant response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": reply
                    }
                )

            except Exception as e:
                st.error(f"Error generating response: {e}")
