from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.agent.graph import graph
from models.health_response import HealthResponse
from models.insight_request import InsightRequest
from config import VERSION
from services.insights_service import InsightsService
from datetime import datetime
import uvicorn


compiled_agent = None
insights_service = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    global compiled_agent
    global insights_service
    try:
        compiled_agent = graph
        insights_service = InsightsService(graph)
        print("LangGraph receipt parser initialized successfully")
        print(f"Graph nodes: {list(compiled_agent.nodes.keys())}")
    except Exception as e:
        print(f"Failed to initialize LangGraph agent: {e}")
        raise
    
    yield  # This separates startup from shutdown
    
    # Shutdown code (optional cleanup)
    print("Shutting down LangGraph receipt parser...")


app = FastAPI(
    title="SkyGeni Agent",
    description="A FastAPI application for parsing receipts using LangGraph.",
    version=VERSION,
    lifespan=lifespan,
    root_path="/api/llm"  # Set root path if needed
)


@app.get("/health")
def health_check():
    """Health check endpoint"""
    graph_info = None
    if compiled_agent is not None:
        try:
            graph_info = {
                "nodes": list(compiled_agent.nodes.keys()),
                "has_subgraphs": True,
                "parallel_processing": True
            }
        except:
            graph_info = {"status": "loaded"}
    
    return HealthResponse(
        status="healthy" if compiled_agent is not None else "unhealthy",
        timestamp=datetime.now().isoformat(),
        version="1.0.0",
        graph_info=graph_info
    )

@app.post("/generate-insights")
async def generate_insights(insight_request:InsightRequest):
    response = await insights_service.get_summary_insights(insight_request)
    return {"status":"success","summary_insights":response}
if __name__ == "__main__":
    uvicorn.run(
        "insights_server:app",
        host="0.0.0.0",
        port=5000,
        reload=True,
        workers=1  # Single worker recommended for stateful graphs
    )




    