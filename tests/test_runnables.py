"""Offline tests of the exact LangChain RunnableBranch/Parallel primitives."""
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnableParallel


def test_branch_selects_right_pipeline():
    branch = RunnableBranch(
        (lambda x: x["category"] == "programming", RunnableLambda(lambda x: "code")),
        (lambda x: x["category"] == "mathematics", RunnableLambda(lambda x: "math")),
        RunnableLambda(lambda x: "general"),
    )
    assert branch.invoke({"category": "programming"}) == "code"
    assert branch.invoke({"category": "mathematics"}) == "math"
    assert branch.invoke({"category": "general"}) == "general"


def test_parallel_produces_multiple_outputs():
    parallel = RunnableParallel(
        main_answer=RunnableLambda(lambda x: "answer for " + x),
        extra_information=RunnableLambda(lambda x: "summary for " + x),
    )
    result = parallel.invoke("question")
    assert set(result) == {"main_answer", "extra_information"}
    assert result["main_answer"] == "answer for question"
    assert result["extra_information"] == "summary for question"
