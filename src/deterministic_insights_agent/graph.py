from langgraph.graph import StateGraph, MessagesState
from langgraph.constants import START,END
from src.deterministic_insights_agent.mcp_client import call_tool

class RootState(MessagesState):
    final_result: dict
    data: dict

async def top_reps_node(state: RootState):
    response = await call_tool("top_reps_tool", state["data"])
    result = response.structured_content
    
    final_result = dict(state.get("final_result", {}))  # copy or create
    final_result["top_reps"] = result["top_reps"]
    
    return { "final_result": final_result}

async def high_potential_node(state: RootState):
    response = await call_tool("high_potential_tool", state["data"])
    result = response.structured_content  # or response.data
    final_result = dict(state.get("final_result", {}))  # copy or create
    final_result["high_potential"] = result["high_potential"]
    
    return { "final_result": final_result}

async def pipeline_burners_node(state: RootState):
    response = await call_tool("pipeline_burners_tool", state["data"])
    result = response.structured_content

    final_result = dict(state.get("final_result", {}))  # copy or create
    final_result["pipeline_burners"] = result["pipeline_burners"]
    
    return { "final_result": final_result}

async def end_node(state: RootState):
    print("✅ Final accumulated result:")
    print(state.get("final_result"))
    return state

graph = (
    StateGraph(RootState)
    .add_node("top_reps_node", top_reps_node)
    .add_node("high_potential_node", high_potential_node)
    .add_node("pipeline_burners_node", pipeline_burners_node)
    .add_node("end_node", end_node)
    .add_edge(START, "top_reps_node")
    .add_edge("top_reps_node", "high_potential_node")
    .add_edge("high_potential_node", "pipeline_burners_node")
    .add_edge("pipeline_burners_node", "end_node")
    .add_edge("end_node", END)
    .compile(name="Deterministic Agent")
)
