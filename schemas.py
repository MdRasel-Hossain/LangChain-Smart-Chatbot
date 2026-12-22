"""Pydantic schemas used for structured model outputs and final validation."""
from typing import Literal
from pydantic import BaseModel, Field

Category = Literal["programming", "mathematics", "general"]


class RouteDecision(BaseModel):
    """Structured LLM classification of the user's question."""
    category: Category = Field(description="Most suitable assistant for the question")
    reason: str = Field(min_length=1, description="Short reason for the selected category")


class AnswerPart(BaseModel):
    """Structured answer returned by the routed model chain."""
    answer: str = Field(min_length=1, description="Clear, helpful answer to the user")


class SummaryPart(BaseModel):
    """Structured summary produced concurrently with the main answer."""
    summary: str = Field(min_length=1, description="One sentence summarizing the topic")
    follow_up: str = Field(min_length=1, description="One useful follow-up question")


class ChatResponse(BaseModel):
    """Final validated response displayed in the Streamlit app."""
    category: Category
    answer: str = Field(min_length=1)
    summary: str = Field(min_length=1)
    follow_up: str = Field(min_length=1)
    route_reason: str = Field(min_length=1)
