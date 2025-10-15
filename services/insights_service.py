from src.agent.graph import RootState as RootStateOriginal
from src.deterministic_insights_agent.graph import RootState as RootStateDeterministic
from models.insight_request import InsightRequest

class InsightsService:
    def __init__(self, agent, root_state_class=None):
        self.agent = agent
        self.root_state_class = root_state_class

    async def get_summary_insights(self, request: InsightRequest):
        root_state = self.root_state_class(data=request.data)
        response = await self.agent.ainvoke(root_state)
        return response["final_result"]
