from typing import TypedDict

from langgraph.graph import StateGraph, END

from generator import ResponseGenerator
from verifier import Verifier


class GraphState(TypedDict):
    question: str
    answer: str
    documents: list
    verified: bool
    reason: str
    retries: int


generator = ResponseGenerator()
verifier = Verifier()


def retrieve_and_generate(state):

    answer, docs = generator.answer(state["question"])

    state["answer"] = answer
    state["documents"] = docs

    return state


def verify_answer(state):

    verified, reason = verifier.verify(
        state["answer"],
        state["documents"]
    )

    state["verified"] = verified
    state["reason"] = reason

    return state


def router(state):

    if state["verified"]:
        return "end"

    if state["retries"] >= 2:
        return "end"

    state["retries"] += 1
    return "retry"


workflow = StateGraph(GraphState)

workflow.add_node("generate", retrieve_and_generate)
workflow.add_node("verify", verify_answer)

workflow.set_entry_point("generate")

workflow.add_edge("generate", "verify")

workflow.add_conditional_edges(
    "verify",
    router,
    {
        "end": END,
        "retry": "generate",
    },
)

graph = workflow.compile()