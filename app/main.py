from fastapi import FastAPI
from app.routes import tasks

app = FastAPI(title="Smart Task Manager API")

app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Task Manager API Running"}
    