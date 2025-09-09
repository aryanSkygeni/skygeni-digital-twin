from pydantic import BaseModel
from typing import Optional, Dict, Any

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str
    graph_info: Optional[Dict[str, Any]] = None