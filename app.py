from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Tracker API"}


@app.get("/tasks/filter")
def filter_tasks(status: str):
    return {"message": "Filtering tasks", "status": status}
