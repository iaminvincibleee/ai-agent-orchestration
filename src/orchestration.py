"""Deterministic agent roles demonstrating bounded handoffs and grounded output."""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Note:
    source: str
    text: str


NOTES = (
    Note("notes/rag.md", "RAG retrieves external evidence at query time and can provide citations, but depends on retrieval quality and source freshness."),
    Note("notes/agents.md", "Multi-agent systems can divide work across roles, but add latency, cost, coordination overhead, and additional failure modes."),
    Note("notes/workflows.md", "A deterministic workflow is often preferable when the task has known steps and does not need adaptive tool selection."),
)


def _terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower())) - {"what", "are", "the", "of", "and", "is", "a", "to", "in", "for"}


def retrieve(query: str, limit: int = 2) -> list[Note]:
    query_terms = _terms(query)
    ranked = sorted(
        NOTES,
        key=lambda note: len(query_terms & _terms(note.text)),
        reverse=True,
    )
    return [note for note in ranked if query_terms & _terms(note.text)][:limit]


def run_single_agent(query: str) -> dict[str, object]:
    evidence = retrieve(query)
    if not evidence:
        return {"mode": "single", "answer": "I could not find relevant evidence in the local notes.", "sources": []}
    answer = " ".join(note.text for note in evidence)
    return {"mode": "single", "answer": answer, "sources": [note.source for note in evidence]}


def run_multi_agent(query: str, max_handoffs: int = 2) -> dict[str, object]:
    if max_handoffs < 2:
        raise ValueError("The research -> analyst -> reviewer workflow requires at least 2 handoffs")

    research = retrieve(query)
    if not research:
        answer = "I could not find relevant evidence in the local notes."
        return {"mode": "multi", "answer": answer, "sources": [], "handoffs": 2}

    draft = " ".join(note.text for note in research)
    # The reviewer only approves a draft that is backed by retrieved note identifiers.
    sources = [note.source for note in research]
    answer = draft if sources else "I could not verify the draft against local evidence."
    return {"mode": "multi", "answer": answer, "sources": sources, "handoffs": 2}
