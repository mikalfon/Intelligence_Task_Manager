from fastapi import APIRouter
from database import agent_db

router = APIRouter()
agent = agent_db.AgentDB()

@router.post("")
def create_new_agent(data):
    return agent.create_agent()








# @router.get("")
# @router.get("/{id}")
# @router.put("/{id}")
# @router.put("/{id}")
# @router.put("/{id}/deactivate")
# @router.get("/{id}/performance")






