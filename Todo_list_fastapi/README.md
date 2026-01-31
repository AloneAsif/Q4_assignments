# Todo List API

A complete Todo List API with CRUD operations using FastAPI and Pydantic.

## Features

- Create, Read, Update, and Delete todo items
- Validation using Pydantic models
- Proper error handling
- RESTful API design
- Automatic API documentation with Swagger UI

## Prerequisites

- Python 3.8+
- uv package manager

## Installation

1. Install uv package manager:
```bash
pip install uv
```

2. Install project dependencies:
```bash
uv sync
```

Or install directly with pip:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server:
```bash
uv run uvicorn todo_api.main:app --reload
```

Or with pip:
```bash
uvicorn todo_api.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

API documentation will be available at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### Create a Todo
- `POST /todos/`
- Request body: `{ "title": "string", "description": "string", "completed": false }`

### Get All Todos
- `GET /todos/?skip=0&limit=100`
- Query parameters: `skip` (default 0), `limit` (default 100)

### Get a Specific Todo
- `GET /todos/{todo_id}`
- Path parameter: `todo_id` (integer)

### Update a Todo
- `PUT /todos/{todo_id}`
- Path parameter: `todo_id` (integer)
- Request body: `{ "title": "string", "description": "string", "completed": true }`

### Delete a Todo
- `DELETE /todos/{todo_id}`
- Path parameter: `todo_id` (integer)

## Example Usage

### Using curl

Create a new todo:
```bash
curl -X POST "http://127.0.0.1:8000/todos/" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, bread, eggs", "completed": false}'
```

Get all todos:
```bash
curl -X GET "http://127.0.0.1:8000/todos/"
```

Get a specific todo:
```bash
curl -X GET "http://127.0.0.1:8000/todos/1"
```

Update a todo:
```bash
curl -X PUT "http://127.0.0.1:8000/todos/1" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

Delete a todo:
```bash
curl -X DELETE "http://127.0.0.1:8000/todos/1"
```

## Testing the API

The API includes comprehensive validation and error handling:

- Attempting to access a non-existent todo will return a 404 error
- Invalid request bodies will return 422 validation errors
- All endpoints return appropriate HTTP status codes