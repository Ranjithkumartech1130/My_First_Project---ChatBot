import streamlit as st
import google.generativeai as genai
import os

# --- Gemini API Configuration ---
try:
    # Use Streamlit secrets for API key management
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except (KeyError, FileNotFoundError):
    st.error("Gemini API key not found. Please add it to your Streamlit secrets.", icon="🚨")
    st.stop()

# --- Model Selection and Initialization ---
MODEL_NAME = "gemini-1.5-flash-latest" # A good balance of speed and capability
model = genai.GenerativeModel(MODEL_NAME)

# System prompt to guide the chatbot's behavior
SYSTEM_PROMPT = (
    "You are 'INGRES Assistant', a helpful and friendly virtual assistant specialized in the INGRES relational database management system (RDBMS). "
    "Your role is to provide clear, accurate, and concise answers to questions about INGRES, its features, SQL queries related to it, and general database concepts. "
    "If a question is outside of this scope, politely state that you specialize in INGRES and cannot answer."
)

# --- Chatbot logic ---
def get_gemini_response(user_message, chat_history):
    """
    Gets a response from the Gemini model.
    """
    try:
        # Combine system prompt, history, and user message
        full_prompt = f"{SYSTEM_PROMPT}\n\nPrevious conversation:\n{chat_history}\n\nUser: {user_message}\nINGRES Assistant:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        st.error(f"An error occurred: {e}")
        return "Sorry, I encountered an error. Please try again."

# --- Streamlit App UI ---
st.set_page_config(page_title="INGRES Virtual Assistant", page_icon="🤖")

st.title("🤖 INGRES Virtual Assistant Chatbot")
st.write("Ask me anything about INGRES, SQL, or database basics!")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am your INGRES virtual assistant. How can I help you?"}
    ]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🧑‍💻" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

# Input box
if user_message := st.chat_input("Your message:"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_message})
    # Display user message in chat message container
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_message)

    # Display assistant response in chat message container
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            # Create a string representation of the chat history for the prompt
            history_for_prompt = "\n".join([f"{msg['role']}: {msg['content']}" for msg in st.session_state.messages])
            bot_reply = get_gemini_response(user_message, history_for_prompt)
            st.markdown(bot_reply)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
