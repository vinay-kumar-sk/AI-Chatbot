import streamlit as st
import os
from datetime import datetime

from chatbot import get_response
from database import save_message, load_messages, clear_messages
from login import login_page

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ---------------- LOGIN ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    login_page()
    st.stop()

USERNAME = st.session_state.username

# ---------------- SIDEBAR ----------------

st.sidebar.title("🤖 AI Chatbot")
st.sidebar.write(f"Welcome, **{USERNAME}**")

st.sidebar.markdown("---")
st.sidebar.subheader("📄 PDF Upload")

uploaded_file = st.sidebar.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:

    if st.sidebar.button("📥 Upload"):

        os.makedirs("uploads", exist_ok=True)

        pdf_path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.sidebar.success("PDF uploaded successfully!")

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

if st.sidebar.button("🗑 Clear Chat"):
    clear_messages(USERNAME)
    st.rerun()

# ---------------- MAIN PAGE ----------------

st.title("🤖 AI Chatbot")

messages = load_messages(USERNAME)

# Display chat history
for role, message, time in messages:

    with st.chat_message(role):
        st.markdown(message)
        st.caption(time)

# ---------------- CHAT ----------------

prompt = st.chat_input("Type your message...")

if prompt:

    current_time = datetime.now().strftime("%I:%M %p")

    save_message(
        USERNAME,
        "user",
        prompt,
        current_time
    )

    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(current_time)

    messages = load_messages(USERNAME)

    conversation = []

    for role, message, time in messages:

        conversation.append({
            "role": role,
            "content": message
        })

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = get_response(conversation)

        ai_time = datetime.now().strftime("%I:%M %p")

        st.markdown(answer)
        st.caption(ai_time)

    save_message(
        USERNAME,
        "assistant",
        answer,
        ai_time
    )

    st.rerun()