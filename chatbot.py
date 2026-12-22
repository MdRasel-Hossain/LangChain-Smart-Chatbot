"""LangChain LCEL composition satisfying FR-2 through FR-5."""
from langchain_core.runnables import RunnableBranch, RunnableParallel

from prompts import (
    ROUTER_PROMPT,
    PROGRAMMING_PROMPT,
    MATHEMATICS_PROMPT,
    GENERAL_PROMPT,
    SUMMARY_PROMPT,
)
from schemas import AnswerPart, ChatResponse, RouteDecision, SummaryPart


def create_router(llm):
    """LLM classification with validated Pydantic RouteDecision."""
    return ROUTER_PROMPT | llm.with_structured_output(
        RouteDecision, method="function_calling"
    )


def create_branch(llm):
    """RunnableBranch chooses one of three independent answer prompt pipelines."""
    output_model = llm.with_structured_output(AnswerPart, method="function_calling")
    programming_chain = PROGRAMMING_PROMPT | output_model
    mathematics_chain = MATHEMATICS_PROMPT | output_model
    general_chain = GENERAL_PROMPT | output_model

    return RunnableBranch(
        (lambda data: data["category"] == "programming", programming_chain),
        (lambda data: data["category"] == "mathematics", mathematics_chain),
        general_chain,
    )


def create_parallel(llm):
    """Run routed answer and independent summary/follow-up simultaneously."""
    summary_chain = SUMMARY_PROMPT | llm.with_structured_output(
        SummaryPart, method="function_calling"
    )
    return RunnableParallel(
        main_answer=create_branch(llm),
        extra_information=summary_chain,
    )


def ask_chatbot(question: str, history: str, llm) -> ChatResponse:
    """Classify, branch, run in parallel, and validate the final structured response."""
    question = question.strip()
    if not question:
        raise ValueError("Please enter a question.")

    route = create_router(llm).invoke({"question": question})
    if not isinstance(route, RouteDecision):
        route = RouteDecision.model_validate(route)

    payload = {
        "question": question,
        "history": history or "No earlier messages.",
        "category": route.category,
    }
    parallel_result = create_parallel(llm).invoke(payload)

    answer = AnswerPart.model_validate(parallel_result["main_answer"])
    extra = SummaryPart.model_validate(parallel_result["extra_information"])

    # Pydantic validates the full response, not only the routing decision.
    return ChatResponse.model_validate({
        "category": route.category,
        "answer": answer.answer,
        "summary": extra.summary,
        "follow_up": extra.follow_up,
        "route_reason": route.reason,
    })
