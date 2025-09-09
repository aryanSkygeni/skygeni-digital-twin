"""LangGraph single-node graph template.

Returns a predefined response. Replace logic and configuration as needed.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, TypedDict

from langgraph.graph import StateGraph,MessagesState
from langgraph.constants import START
from langgraph.runtime import Runtime
from langchain_core.messages import AIMessage




class RootState(MessagesState):
    final_result:Any


async def call_model(state: RootState, runtime: Runtime) -> Dict[str, Any]:
    """Process input and returns output.

    Can use runtime context to alter behavior.
    """
    response = AIMessage(content="This is the response")
    return {
        "messages":response,
        "final_result":"this is the final response"
    }


# Define the graph
graph = (
    StateGraph(RootState)
    .add_node(call_model)
    .add_edge(START, "call_model")
    .compile(name="SkyGeni Agent")
)
