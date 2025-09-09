from typing import Optional, Dict, Any
from pydantic import BaseModel

class InsightRequest(BaseModel):
    filters: Optional[Any]  # JSON data for filters as a dictionary
    data: Optional[Any]                # Data for the filters (can be any type)
