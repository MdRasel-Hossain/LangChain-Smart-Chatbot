# LangChain Smart Chatbot

**A simple AI chatbot built with LangChain, Groq, Pydantic, and Streamlit.**

## About the project

I built this project to practise how different LangChain components work together in a real chatbot. The chatbot can answer questions about programming, mathematics, and general topics. It first identifies the type of question, then selects a suitable prompt to generate a response.

I also wanted the chatbot to do more than give a single answer. It creates a short summary and suggests a follow-up question, while keeping the results in a structured format that can be checked and displayed clearly.

## Main features

- **Question routing:** Uses `RunnableBranch` to choose between programming, mathematics, and general assistant prompts.
- **Parallel processing:** Uses `RunnableParallel` to generate the main answer alongside a short summary and follow-up question.
- **Structured responses:** Uses Pydantic models to validate the route decision, generated output, and final response.
- **Interactive chat:** Uses Streamlit for a simple chat interface, session-based conversation history, and a clear-chat option.
- **Transparent output:** Shows the selected category, answer, summary, follow-up, and validated JSON response.
- **Secure configuration:** Loads the Groq API key from a local `.env` file.

## Technologies used

Python · LangChain · Groq · Pydantic · Streamlit · Pytest

## How it works

1. A user asks a question in the Streamlit chat interface.
2. A language model classifies it as `programming`, `mathematics`, or `general`.
3. `RunnableBranch` chooses the matching prompt and answer chain.
4. `RunnableParallel` runs the main answer chain and an independent summary/follow-up chain.
5. Pydantic validates the combined response, which Streamlit displays along with its JSON structure.

**Note:** Because the two chains run in parallel, the summary describes the user's question or topic rather than summarizing the already-generated answer.

## Project structure

```text
LangChain-Smart-Chatbot/
├── app.py              # Streamlit chat interface
├── chatbot.py          # Routing, parallel chains, response validation
├── prompts.py          # PromptTemplate definitions
├── schemas.py          # Pydantic response models
├── requirements.txt    # Project dependencies
├── .env.example        # Example API-key configuration
├── .gitignore
├── README.md
└── tests/              # Automated tests
```

## Getting started

Use a compatible Python version and run these commands from the project folder:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and add your own `GROQ_API_KEY`. Never commit this file or share your API key. The selected Groq model needs to support structured output.

Start the chatbot:

```bash
python -m streamlit run app.py
```

Open the local address displayed in the terminal (usually `http://localhost:8501`).

## Example questions

- **Programming:** Write a Python function to check if a number is prime.
- **Mathematics:** Solve 3x + 7 = 22 step by step.
- **General:** What are the benefits of learning artificial intelligence?

You can expand **View Pydantic Structured Output (JSON)** below a response to inspect the validated fields.

## Testing

Run the automated tests with:

```bash
python -m pytest -q
```

During local development, all **5 automated tests passed**. I also tested the programming, mathematics, and general routes in the Streamlit app. These tests do not guarantee that every future response will be correct.

## What I learned

This project helped me understand how to build a chatbot using separate, reusable LangChain components. I gained practical experience in routing questions, running independent tasks in parallel, validating LLM outputs, and presenting the results in a web interface.

*This is a general-purpose chatbot, not a document-retrieval (RAG) application.*
