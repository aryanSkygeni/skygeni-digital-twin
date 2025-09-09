from src.agent.graph import RootState
from models.insight_request import InsightRequest
from langchain_core.messages import HumanMessage
class InsightsService:
    def __init__(self,agent):
        self.agent = agent
    async def get_summary_insights(self,request:InsightRequest):
        root_state = RootState(messages=[HumanMessage(content="What is the message")])
        response = await self.agent.ainvoke(root_state)
        return response["final_result"]