from fastapi import APIRouter

from database import mission_db

router = APIRouter()
mission = mission_db.MissionDB()


@router.post("")
def create_mission(data: dict):
    return mission.create_mission(data)


@router.get("")
def get_all_missions():
    return mission.get_all_missions()


@router.get("/{id}")
def get_mission_by_id(id: int):
    return mission.get_mission_by_id()




@router.put("/{id}/assign/{agent_id}")
def assign():
    return {"message": "not ready"}


@router.put("/{id}/start")
def start():
    return {"message": "not ready"}


@router.put("/{id}/complete")
def complete():
    return {"message": "not ready"}


@router.put("/{id}/fail")
def fail():
    return {"message": "not ready"}


@router.put("/{id}/cancel")
def cancelcancel():
    return {"message": "not ready"}








