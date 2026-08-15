from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

# Our in-memory "database" (a simple Python list)
tasks = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Read API docs", "done": False},
    {"id": 3, "title": "Drink water", "done": True}
]

@app.get("/")
def read_root():
    return {
        "name": "Task API", 
        "version": "1.0", 
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}

# Returns the whole list of tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# Returns a single task based on the ID in the URL path
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    # Loop through our list to find the matching ID
    for task in tasks:
        if task["id"] == task_id:
            return task
            
    # If the loop finishes and nothing was found, return a 404
    return JSONResponse(
        status_code=404, 
        content={"error": f"Task {task_id} not found"}
    )