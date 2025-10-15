from fastapi import FastAPI
from contextlib import asynccontextmanager
from datetime import datetime
import uvicorn

# Agents and RootState classes
from src.agent.graph import graph as original_graph, RootState as RootStateOriginal
from src.deterministic_insights_agent.graph import graph as deterministic_graph, RootState as RootStateDeterministic

# Services
from services.insights_service import InsightsService

# Models
from models.health_response import HealthResponse
from models.insight_request import InsightRequest

from config import VERSION

# --------------------
# JSON Transformer
# --------------------
def transform_json(raw_json: dict) -> dict:
    final_data = raw_json.get("message", {}).get("final", [])
    labels = raw_json.get("message", {}).get("labels", [])
    reps = [row for row in final_data if row.get("Name", "").lower() != "total"]
    total = next((row for row in final_data if row.get("Name", "").lower() == "total"), {})

    return {
        "success": raw_json.get("success", False),
        "data": {
            "reps": reps,
            "aggregates": {"total": total},
            "labels": labels
        }
    }

# --------------------
# Global services
# --------------------
original_service = None
deterministic_service = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global original_service, deterministic_service
    try:
        original_service = InsightsService(original_graph, RootStateOriginal)
        deterministic_service = InsightsService(deterministic_graph, RootStateDeterministic)

        print("LangGraph agents initialized successfully")
        print(f"Original agent nodes: {list(original_graph.nodes.keys())}")
        print(f"Deterministic agent nodes: {list(deterministic_graph.nodes.keys())}")

    except Exception as e:
        print(f"Failed to initialize agents: {e}")
        raise

    yield
    print("Shutting down LangGraph agents...")

# --------------------
# FastAPI app
# --------------------
app = FastAPI(
    title="SkyGeni Agent",
    version=VERSION,
    lifespan=lifespan,
    root_path="/api/llm"
)

# --------------------
# Health check
# --------------------
@app.get("/health")
def health_check():
    graph_info = {
        "original_agent_nodes": list(original_graph.nodes.keys()) if original_graph else None,
        "deterministic_agent_nodes": list(deterministic_graph.nodes.keys()) if deterministic_graph else None
    }
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        version=VERSION,
        graph_info=graph_info
    )

# --------------------
# Original agent endpoint
# --------------------
@app.post("/generate_insights")
async def generate_insights(insight_request: InsightRequest):
    insight_request.data = transform_json(insight_request.data)
    result = await original_service.get_summary_insights(insight_request)
    return {"status": "success", "summary_insights": result}

# --------------------
# Deterministic agent endpoint
# --------------------
@app.post("/generate_deterministic_insights")
async def generate_deterministic_insights(insight_request: InsightRequest):
    insight_request.data = transform_json(insight_request.data)
    result = await deterministic_service.get_summary_insights(insight_request)
    return {"status": "success", "summary_insights": result}

# --------------------
# Run server
# --------------------
if __name__ == "__main__":
    uvicorn.run(
        "insights_server:app",
        host="0.0.0.0",
        port=5000,
        reload=True,
        workers=1
    )
