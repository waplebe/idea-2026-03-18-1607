from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///tasks.db")

# Data model for a task
class Task(BaseModel):
    id: int
    title: str
    description: str

# In-memory task storage (replace with a database for production)
tasks = []
next_id = 1

# Create a task
@app.post("/tasks/", response_model=Task, status_code=201)
def create_task(task: Task):
    global next_id
    task.id = next_id
    tasks.append(task)
    next_id += 1
    return task

# Get all tasks
@app.get("/tasks/", response_model=List[Task])
def read_tasks():
    return tasks

# Get a specific task by ID
@app.get("/tasks/{id}", response_model=Task)
def read_task(id: int):
    for task in tasks:
        if task.id == id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# Update a specific task by ID
@app.put("/tasks/{id}", response_model=Task)
def update_task(id: int, task: Task):
    for i, t in enumerate(tasks):
        if t.id == id:
            task.id = id
            tasks[i] = task
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# Delete a specific task by ID
@app.delete("/tasks/{id}")
def delete_task(id: int):
    for i, task in enumerate(tasks):
        if task.id == id:
            del tasks[i]
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")