import os
from typing import Literal, Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="TaskPulse API")

APP_ENV = os.getenv("APP_ENV", "development")
PORT = int(os.getenv("PORT", "8000"))
EXPORT_BUCKET_NAME = os.getenv("EXPORT_BUCKET_NAME", "")
MAX_EXPORT_ROWS = int(os.getenv("MAX_EXPORT_ROWS", "500"))

TASKS: list[dict] = [
    {"id": 1, "title": "Set up CI pipeline", "status": "done", "priority": "medium"},
    {"id": 2, "title": "Write API tests", "status": "open", "priority": "high"},
]


class TaskCreate(BaseModel):
    title: str
    priority: Literal["low", "medium", "high"] = "medium"


@app.get("/health")
def health():
    return {"status": "ok", "env": APP_ENV}


@app.get("/tasks")
def list_tasks(status: Optional[Literal["open", "done"]] = Query(default=None)):
    if status:
        return {"tasks": [t for t in TASKS if t["status"] == status]}
    return {"tasks": TASKS}


@app.post("/tasks")
def create_task(payload: TaskCreate):
    task = {
        "id": len(TASKS) + 1,
        "title": payload.title,
        "status": "open",
        "priority": payload.priority,
    }
    TASKS.append(task)
    return task


@app.post("/tasks/export")
def export_tasks(limit: int = Query(default=100, le=MAX_EXPORT_ROWS)):
    if not EXPORT_BUCKET_NAME:
        raise HTTPException(
            status_code=500,
            detail="EXPORT_BUCKET_NAME environment variable is required for export.",
        )
    exported = TASKS[:limit]
    return {
        "bucket": EXPORT_BUCKET_NAME,
        "exported_count": len(exported),
        "max_allowed": MAX_EXPORT_ROWS,
    }