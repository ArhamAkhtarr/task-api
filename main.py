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

# Create a new task
@app.post("/tasks", status_code=201)
def create_task(payload: dict = {}):
    # 1. Validate the input (title must exist and not be empty)
    title = payload.get("title", "").strip()
    if not title:
        return JSONResponse(
            status_code=400, 
            content={"error": "Title is missing or empty"}
        )
    
    # 2. Find the highest existing ID and add 1 for the new task
    new_id = max([task["id"] for task in tasks]) + 1 if tasks else 1
    
    # 3. Create the new task object
    new_task = {
        "id": new_id,
        "title": title,
        "done": False
    }
    
    # 4. Add it to our database and return the receipt
    tasks.append(new_task)
    return new_task