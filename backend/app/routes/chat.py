from fastapi import APIRouter
from app.agents.langgraph_agent import build_agent

router = APIRouter()
agent = build_agent()

@router.post("/chat")
def chat(input: dict):
    result = agent.invoke({"input": input["message"]})
    return result