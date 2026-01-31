from fastapi import FastAPI, HTTPException, status
from typing import List

from todo_api.database import db
from todo_api.schemas import Todo, TodoCreate, TodoUpdate

app = FastAPI(
    title="Todo List API",
    description="A complete Todo List API with CRUD operations using FastAPI and Pydantic",
    version="1.0.0"
)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo List API"}


@app.post("/todos/", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo_create: TodoCreate):
    """
    Create a new todo item.
    """
    return db.create_todo(todo_create)


@app.get("/todos/", response_model=List[Todo])
def read_todos(skip: int = 0, limit: int = 100):
    """
    Get all todo items with optional pagination.
    """
    all_todos = db.get_all_todos()
    return all_todos[skip: skip + limit]


@app.get("/todos/{todo_id}", response_model=Todo)
def read_todo(todo_id: int):
    """
    Get a specific todo item by ID.
    """
    todo = db.get_todo(todo_id)
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found"
        )
    return todo


@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_update: TodoUpdate):
    """
    Update a specific todo item by ID.
    """
    updated_todo = db.update_todo(todo_id, todo_update)
    if updated_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found"
        )
    return updated_todo


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    """
    Delete a specific todo item by ID.
    """
    success = db.delete_todo(todo_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found"
        )
    return