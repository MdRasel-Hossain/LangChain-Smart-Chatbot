"""Streamlit app: visualizes both the chatbot and final Pydantic structured output."""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from chatbot import ask_chatbot
from schemas import ChatResponse

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

st.set_page_config(page_title="LangChain Smart Chatbot", page_icon="🤖")
st.title("LangChain Smart Chatbot")
st.caption("RunnableBranch + RunnableParallel + Pydantic Structured Output")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About the project")
    st.write("The chatbot selects Programming, Mathematics or General using "
             "RunnableBranch, while RunnableParallel creates an answer and "
             "a summary with a follow-up question at the same time.")
    model_id = st.text_input("Groq model ID", value="openai/gpt-oss-20b")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is missing. Create .env using .env.example.")
    st.stop()

@st.cache_resource(show_spinner="Initializing Groq model...")
def get_model(name: str):
    return ChatGroq(model=name, temperature=0)

try:
    llm = get_model(model_id)
except Exception:
    st.error("Unable to initialize the selected Groq model.")
    st.stop()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("structured"):
            data = ChatResponse.model_validate(message["structured"])
            st.caption(f"Route: {data.category} — {data.route_reason}")
            st.write("**Summary:**", data.summary)
            st.write("**Suggested follow-up:**", data.follow_up)
            with st.expander("View Pydantic Structured Output (JSON)"):
                st.json(data.model_dump())

question = st.chat_input("Ask about programming, mathematics, or anything else...")
if question:
    # Use history from earlier turns only, avoiding the latest question twice.
    previous = st.session_state.messages[-8:]
    history = "\n".join(
        f"{item['role']}: {item['content'][:900]}" for item in previous
    ) or "No earlier messages."
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Routing and generating the structured response..."):
            try:
                response = ask_chatbot(question, history, llm)

            except Exception as e:
                import traceback

                traceback.print_exc()

                st.error(f"Error Type: {type(e).__name__}")
                st.error("Could not generate an answer. Check the terminal.")
            else:
                st.markdown(response.answer)
                st.caption(f"Route: {response.category} — {response.route_reason}")
                st.write("**Summary:**", response.summary)
                st.write("**Suggested follow-up:**", response.follow_up)
                with st.expander("View Pydantic Structured Output (JSON)"):
                    st.json(response.model_dump())
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response.answer,
                    "structured": response.model_dump(),
                })
