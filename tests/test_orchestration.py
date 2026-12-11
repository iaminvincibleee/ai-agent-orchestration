import pytest

from src.orchestration import run_multi_agent, run_single_agent


def test_single_agent_returns_grounded_answer_and_sources():
    result = run_single_agent("How does RAG retrieve evidence?")
    assert result["sources"]
    assert "retrieves external evidence" in result["answer"]


def test_multi_agent_hands_off_through_three_roles():
    result = run_multi_agent("What are the trade-offs of multi-agent systems?")
    assert result["mode"] == "multi"
    assert result["handoffs"] == 2
    assert result["trace"] == ["researcher", "analyst", "reviewer"]
    assert result["sources"]


def test_multi_agent_requires_handoff_budget():
    with pytest.raises(ValueError, match="at least 2 handoffs"):
        run_multi_agent("RAG", max_handoffs=1)


def test_unknown_query_abstains():
    assert run_single_agent("What is the weather on Mars?")["sources"] == []
