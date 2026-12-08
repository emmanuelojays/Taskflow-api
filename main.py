from fastapi import FastAPI, HTTPException

app = FastAPI()

tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "completed": False
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to TaskFlow API"}


@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )