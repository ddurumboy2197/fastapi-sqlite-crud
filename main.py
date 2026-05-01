from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import sqlite3

app = FastAPI()

# SQLite database connection
conn = sqlite3.connect('tasks.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT,
        completed INTEGER DEFAULT 0
    )
''')

# Pydantic models for task
class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: int

# Get all tasks
@app.get("/tasks/")
async def get_tasks():
    cursor.execute('SELECT * FROM tasks')
    tasks = cursor.fetchall()
    return [{"id": task[0], "title": task[1], "description": task[2], "completed": task[3]} for task in tasks]

# Get task by id
@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    task = cursor.fetchone()
    if task:
        return {"id": task[0], "title": task[1], "description": task[2], "completed": task[3]}
    else:
        raise HTTPException(status_code=404, detail="Task not found")

# Create new task
@app.post("/tasks/")
async def create_task(task: Task):
    cursor.execute('INSERT INTO tasks (title, description, completed) VALUES (?, ?, ?)', (task.title, task.description, task.completed))
    conn.commit()
    return {"id": cursor.lastrowid, "title": task.title, "description": task.description, "completed": task.completed}

# Update task
@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: Task):
    cursor.execute('UPDATE tasks SET title = ?, description = ?, completed = ? WHERE id = ?', (task.title, task.description, task.completed, task_id))
    conn.commit()
    return {"id": task_id, "title": task.title, "description": task.description, "completed": task.completed}

# Delete task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    return {"message": "Task deleted successfully"}
```

Bu kod FastAPI va SQLite orqali "tasks" uchun CRUD (Create, Read, Update, Delete) operatsiyalari uchun REST API yo'nalishi yaratadi.
