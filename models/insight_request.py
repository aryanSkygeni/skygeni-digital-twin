from pydantic import BaseModel
from typing import Any, Dict

class InsightRequest(BaseModel):
    data: Dict[str, Any]
