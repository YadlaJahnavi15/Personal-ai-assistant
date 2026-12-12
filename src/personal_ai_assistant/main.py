
from dotenv import load_dotenv
from groq import Groq, AuthenticationError, RateLimitError, APIConnectionError, APIStatusError
import os
import streamlit as st
'''load_dotenv()

api_key = os.getenv("GROQ_API_KEY")'''

load_dotenv()

api_key = st.secrets.get(
    "GROQ_API_KEY",
    os.getenv("GROQ_API_KEY")
)
if not api_key:
    st.error("GROQ_API_KEY not found. Please check your Secrets.")
    st.stop()
client = Groq(api_key=api_key)

# Store conversation messages
chat_history = [
    {
        "role": "system",
        "content": "You are a friendly AI tutor. Explain concepts in simple English with examples. Help beginners learn step by step."
    }
]

while True:

    # Get input from the user
    question = input("You: ")

    # Check for empty input
    if not question.strip():
        print("AI: Please enter a message.")
        continue

    # Exit the chatbot
    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    # Add user message to history
    chat_history.append({
        "role": "user",
        "content": question
    })

    # Send request to Groq
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=chat_history
        )

        answer = response.choices[0].message.content

        print("AI:", answer)

        chat_history.append({
            "role": "assistant",
            "content": answer
        })

    except AuthenticationError:
        print("AI: Invalid API key. Please check your API key.")

    except RateLimitError:
        print("AI: Too many requests. Please wait and try again.")

    except APIConnectionError:
        print("AI: Connection problem. Please check your internet.")

    except APIStatusError as e:
        print("AI: Groq API error:", e.status_code)

    except Exception as e:
        print("AI: Unexpected error:", e)
