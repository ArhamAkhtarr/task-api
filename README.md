# Task API

A simple, in-memory CRUD API for managing a to-do list, built with Python and FastAPI.

## How to run the server

1. Install FastAPI and Uvicorn: `pip install fastapi "uvicorn[standard]"`
2. Start the server: `uvicorn main:app --reload`
3. View the visual documentation at `http://localhost:8000/docs`

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/` | API info |
| GET | `/health` | Server health check |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{id}` | Get a specific task |
| POST | `/tasks` | Create a new task (requires title) |
| PUT | `/tasks/{id}` | Update a task's title or done status |
| DELETE | `/tasks/{id}` | Remove a task |

## Sample curl test

Here is the output from testing the Create (POST) endpoint:
$ curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
HTTP/1.1 201 Created
date: Sat, 15 Aug 2026 13:48:00 GMT
server: uvicorn
content-length: 44
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
## Swagger UI

![Swagger Documentation](./swagger.png)