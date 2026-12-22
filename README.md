# LangChain Smart Chatbot — RunnableBranch & RunnableParallel

A small student-built **Streamlit chatbot** demonstrating LangChain LCEL routing, parallel execution and **Pydantic Structured Output**. The project follows the provided Project Requirements Specification (PRS) v1.0.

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

Unit tests cover Pydantic validation and LangChain branching/parallel primitives. They do not call the remote LLM; integration requires a valid API key and connectivity.

## PRS rubric mapping (100 marks)

| Requirement | Marks | Code |
| --- | ---: | --- |
| FR-2 `PromptTemplate` | 10 | `prompts.py`, imported by `chatbot.py` |
| FR-3 Pydantic Structured Output | 20 | `schemas.py`, `with_structured_output`, `ChatResponse.model_validate`, `st.json` |
| FR-4 RunnableBranch | 25 | `create_branch()` in `chatbot.py` |
| FR-5 RunnableParallel | 25 | `create_parallel()` in `chatbot.py` |
| FR-6 Streamlit chat/history | 10 | `app.py` |
| Code quality, structure and docs | 10 | modules, README, tests, `.gitignore` |

## Submission

Submit **only the GitHub repository URL** as required by the PRS. The GitHub repository must contain source code, `README.md`, `requirements.txt`, and `.env.example`. The ZIP package is for local setup, **not** for assignment submission. Never upload `.env`, actual API keys, or sensitive files.

## Notes

- The LLM route decision can vary for ambiguous requests. `temperature=0` improves consistency but does not guarantee identical outputs.
- A summary runs concurrently with the answer, so it summarizes the **question/topic**, not the generated answer itself.
- The user-visible session shows conversation history; the last 8 messages are also summarized as plain text in each answer prompt. This is not persistent memory.
- Groq model support and API access can change. If structured output fails, check whether your chosen model supports `function_calling`.
- Do not claim real API integration tests passed unless you ran them yourself.
