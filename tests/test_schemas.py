"""Offline unit tests for the final Pydantic schema (no API key needed)."""
import pytest
from pydantic import ValidationError
from schemas import ChatResponse, RouteDecision, AnswerPart, SummaryPart


def test_route_category_is_restricted():
    assert RouteDecision(category="mathematics", reason="An equation").category == "mathematics"
    with pytest.raises(ValidationError):
        RouteDecision(category="sports", reason="Not a supported branch")


def test_structured_parts_validate():
    assert AnswerPart(answer="Use a for loop.").answer
    assert SummaryPart(summary="Coding question.", follow_up="Want an example?").follow_up
    with pytest.raises(ValidationError):
        AnswerPart(answer="")


def test_final_chat_response_validation():
    item = ChatResponse.model_validate({
        "category": "programming",
        "answer": "Use Python's sorted() function.",
        "summary": "Sorting a list in Python.",
        "follow_up": "Would you like an example?",
        "route_reason": "The question is about code.",
    })
    assert item.model_dump()["category"] == "programming"
    with pytest.raises(ValidationError):
        ChatResponse(category="programming", answer="Only answer")
