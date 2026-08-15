from fastapi import FastAPI, Response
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
    """Returns basic information about the API."""
    return {
        "name": "Task API", 
        "version": "1.0", 
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health_check():
    """Checks if the server is alive and running."""
    return {"status": "ok"}

# Returns the whole list of tasks
@app.get("/tasks")
def get_tasks():
    """Retrieve the full list of all current tasks."""
    return tasks

# Returns a single task based on the ID in the URL path
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """Retrieve a single task by its ID."""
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
    """Create a new task by providing a JSON body with a 'title'."""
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

# Update an existing task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, payload: dict = {}):
    """Update an existing task's title or done status."""
    # Validate that they actually sent some data
    if not payload:
        return JSONResponse(
            status_code=400, 
            content={"error": "Request body cannot be empty"}
        )

    # Find the task
    for task in tasks:
        if task["id"] == task_id:
            # Update title if they sent one
            if "title" in payload:
                title = str(payload["title"]).strip()
                if not title:
                    return JSONResponse(
                        status_code=400, 
                        content={"error": "Title cannot be empty"}
                    )
                task["title"] = title
            
            # Update done status if they sent one
            if "done" in payload:
                task["done"] = bool(payload["done"])
            
            return task # Return the updated task

    # If the loop finishes and nothing was found
    return JSONResponse(
        status_code=404, 
        content={"error": f"Task {task_id} not found"}
    )

# Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task from the list by its ID."""
    # Loop through the tasks with their list index
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[index] # Remove from the list
            return Response(status_code=204) # 204 means success, but no content to return
            
    # If the loop finishes and nothing was found
    return JSONResponse(
        status_code=404, 
        content={"error": f"Task {task_id} not found"}
    )