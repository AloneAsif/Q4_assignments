import asyncio
import httpx
import pytest
from todo_api.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_create_todo():
    """Test creating a new todo"""
    response = client.post(
        "/todos/",
        json={"title": "Test todo", "description": "A test todo item", "completed": False}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test todo"
    assert data["description"] == "A test todo item"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_get_all_todos():
    """Test getting all todos"""
    # First create a todo
    client.post(
        "/todos/",
        json={"title": "Another test todo", "description": "Another test todo item", "completed": True}
    )
    
    response = client.get("/todos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1


def test_get_todo_by_id():
    """Test getting a specific todo by ID"""
    # Create a todo first
    create_response = client.post(
        "/todos/",
        json={"title": "Get test todo", "description": "A todo for get test", "completed": False}
    )
    todo_id = create_response.json()["id"]
    
    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == todo_id
    assert data["title"] == "Get test todo"


def test_get_nonexistent_todo():
    """Test getting a nonexistent todo"""
    response = client.get("/todos/99999")
    assert response.status_code == 404


def test_update_todo():
    """Test updating a todo"""
    # Create a todo first
    create_response = client.post(
        "/todos/",
        json={"title": "Original title", "description": "Original description", "completed": False}
    )
    todo_id = create_response.json()["id"]
    
    # Update the todo
    update_response = client.put(
        f"/todos/{todo_id}",
        json={"title": "Updated title", "completed": True}
    )
    assert update_response.status_code == 200
    data = update_response.json()
    assert data["title"] == "Updated title"
    assert data["completed"] is True


def test_update_nonexistent_todo():
    """Test updating a nonexistent todo"""
    response = client.put(
        "/todos/99999",
        json={"title": "Updated title"}
    )
    assert response.status_code == 404


def test_delete_todo():
    """Test deleting a todo"""
    # Create a todo first
    create_response = client.post(
        "/todos/",
        json={"title": "ToDelete", "description": "A todo to delete", "completed": False}
    )
    todo_id = create_response.json()["id"]
    
    # Delete the todo
    delete_response = client.delete(f"/todos/{todo_id}")
    assert delete_response.status_code == 204
    
    # Verify it's gone
    get_response = client.get(f"/todos/{todo_id}")
    assert get_response.status_code == 404


def test_delete_nonexistent_todo():
    """Test deleting a nonexistent todo"""
    response = client.delete("/todos/99999")
    assert response.status_code == 404


def test_main_endpoint():
    """Test the main endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Welcome to the Todo List API"