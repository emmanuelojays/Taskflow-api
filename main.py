from fastapi import FastAPI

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