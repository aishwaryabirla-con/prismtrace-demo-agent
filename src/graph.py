"""LangGraph wiring — the token that makes discovery report LangGraph."""
from langgraph.graph import StateGraph, END

from src.agent import handle


def build_graph():
    g = StateGraph(dict)
    g.add_node("triage", lambda s: {**s, "answer": handle(s["question"], s["account_id"])})
    g.set_entry_point("triage")
    g.add_edge("triage", END)
    return g.compile()
