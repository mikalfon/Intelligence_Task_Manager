from fastapi import APIRouter


from database import agent_db

router = APIRouter()
agent = agent_db.AgentDB()




@router.post("")
def create_new_agent(data: dict):
    return agent.create_agent(data)




@router.get("")
def return_all_agents():
    return agent.get_all_agents()



@router.get("/{id}")
def get_agent_by_id_number(id: int):
    return agent.get_agent_by_id(id)




@router.put("/{id}")
def update_agent_info( data: dict ,id: int):
    return agent.update_agent(data,id)




@router.put("/{id}/deactivate")
def deactivate_agent(id: int):
    return agent.deactivate_agent(id)






@router.get("/{id}/performance") 
def performance():
    return {"message": "not ready"}







