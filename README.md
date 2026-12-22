# LangChain Smart Chatbot — RunnableBranch & RunnableParallel

A small lt **Streamlit chatbot** demonstrating LangChain LCEL routing, parallel execution and **Pydantic Structured Output**. 

## Overview

The chatbot accepts a user question. A Groq-hosted language model first classifies the question as **programming**, **mathematics** or **general**. `RunnableBranch` chooses the correct prompt and model chain. `RunnableParallel` then runs two independent tasks using the same input: generating a **main answer** and generating a **summary plus follow-up question**. The main answer and parallel summary are returned by the LLM as **Pydantic models**. The app builds and validates the full `ChatResponse` model and displays its fields and JSON in Streamlit.

It is a **general-purpose chatbot, not a document-retrieval (RAG) chatbot**. No PDF upload or vector database is necessary for this PRS.

## Features

- **PromptTemplate**: dynamic `{question}`, `{history}`, `{category}` input variables in `prompts.py`.
- **Pydantic Structured Output**: `model.with_structured_output(...)` generates `RouteDecision`, `AnswerPart`, and `SummaryPart` objects; `ChatResponse.model_validate(...)` validates the complete user-facing response. Final JSON is displayed in Streamlit.
- **RunnableBranch**: programming, mathematics and general prompt pipelines, selected by category.
- **RunnableParallel**: concurrent main answer and summary/follow-up chains.
- **Streamlit**: chat input, chat history, AI responses, optional clear-chat button, and inspectable structured JSON.
- **Security**: Groq API key in local `.env`, excluded via `.gitignore`.

## Workflow

```text
User question
    |
    v
PromptTemplate -> Groq + Pydantic RouteDecision
    |
    v
RunnableParallel ----------------------------+
    |                                        |
    v                                        v
RunnableBranch                         Summary PromptTemplate
    |                                        |
    +-- programming PromptTemplate           v
    +-- mathematics PromptTemplate      Groq + Pydantic SummaryPart
    +-- general PromptTemplate               |
    |                                        |
    v                                        |
Groq + Pydantic AnswerPart                   |
    |                                        |
    +-------------------+--------------------+
                        |
                        v
           Pydantic ChatResponse validation
                        |
                        v
              Streamlit chat and JSON
```

The `RunnableParallel` graph is parallel **after routing**. The `RunnableBranch` belongs to the answer arm. This is equivalent in purpose to the PRS example and makes both components observable.

## Structure

```text
LangChain_PRS_Complete_Project/
├── app.py                # Streamlit UI and structured response display
├── chatbot.py            # Router, RunnableBranch, RunnableParallel, final validation
├── prompts.py            # LangChain PromptTemplate definitions
├── schemas.py            # Pydantic BaseModel response schemas
├── requirements.txt      # Python dependencies
├── .env.example          # Placeholder (safe to commit)
├── .gitignore            # Protects secrets
├── README.md
└── tests/
    ├── test_schemas.py
    └── test_runnables.py
```

## Installation and run

Python 3.11+ is recommended, using a supported version of the listed dependencies. Run these commands **from the extracted project directory**:

```bash
python -m venv .venv
source .venv/bin/activate     # macOS/Linux
python -m pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and set your own working Groq key as `GROQ_API_KEY="..."`. Never share or commit this file. You may adjust the Groq model in the sidebar; the chosen model must support structured tool/function calling.

```bash
python -m streamlit run app.py
```

Open the local Streamlit address shown in Terminal, usually `http://localhost:8501`.

### Try these prompts

- Programming: `Write Python code to find the largest number in a list.`
- Mathematics: `Explain how to solve 2x + 5 = 13.`
- General: `What is a good way to plan my study schedule?`

Open **View Pydantic Structured Output (JSON)** under each assistant response to inspect `category`, `answer`, `summary`, `follow_up`, and `route_reason`.

## Offline tests

```bash
python -m pytest -q
```


