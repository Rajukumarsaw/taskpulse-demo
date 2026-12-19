import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="TaskPulse API")

APP_ENV = os.getenv("APP_ENV", "development")
PORT = int(os.getenv("PORT", "8000"))

TASKS: list[dict] = [
    {"id": 1, "title": "Set up CI pipeline", "status": "done"},
    {"id": 2, "title": "Write API tests", "status": "open"},
]


class TaskCreate(BaseModel):
    title: str


@app.get("/health")
def health():
    return {"status": "ok", "env": APP_ENV}


@app.get("/tasks")
def list_tasks():
    return {"tasks": TASKS}


@app.post("/tasks")
def create_task(payload: TaskCreate):
    task = {"id": len(TASKS) + 1, "title": payload.title, "status": "open"}
    TASKS.append(task)
    return task