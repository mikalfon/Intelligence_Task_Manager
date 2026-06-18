from fastapi import FastAPI
import uvicorn
import logging


from database import db_connection
from routes import agent_routes
from routes import mission_routes
# from routes import report_routes



logger = logging.basicConfig(
     filename='logs.file.log',
     level=logging.INFO, 
     format= '%(asctime)s | %(levelname)s | %(message)s',
    )

logger  = logging.getLogger()



db_connection.create_tables()



app = FastAPI()

app.include_router(agent_routes.router, prefix="/agents")
app.include_router(mission_routes.router, prefix="/missions")
# app.include_router(report_routes.router, prefix="/reports")




logger.info("main page")
@app.get("/home")
def home_page ():
    return {"message": "welcome home"}









if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port = 8000, reload=True)