import streamlit as st

# Page settings
st.set_page_config(
    page_title="Chat App",
    layout="centered"
)

st.title(" Chat App")
st.caption("This app simulates chatbot replies locally without using any external LLM or API.")


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I am a mock assistant. Type a message and I will reply locally."
        }
    ]



def generate_mock_reply(user_message: str) -> str:

    message = user_message.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you today?"
    
    elif "how are you" in message:
        return "I'm fine, thank you! How about you?"

    elif "name" in message:
        return "My name is Mock Assistant. I am a simple chatbot built with Streamlit without using any external LLM or API."

    

    elif "python" in message:
        return "Python is a  programming language used for web apps, data science, AI, and automation."

    elif "streamlit" in message:
        return "Streamlit is a Python framework used to build interactive web apps."


    elif "api" in message or "llm" in message or "chatgpt" in message:
        return "This project does not use any external API or LLM. All replies are generated locally using a Python function."

    elif "bye" in message or "goodbye" in message:
        return "Goodbye! Thanks for trying the  chat app see you later!."
    
    else:
        return f"I received your message: '{user_message}'. This is a simulated local reply."


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    assistant_reply = generate_mock_reply(user_input)

    st.session_state.messages.append({"role": "assistant", "content": assistant_reply})

    st.rerun()


if st.button("Clear chat"):
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Chat cleared. Start a new conversation!"
        }
    ]
    st.rerun()

