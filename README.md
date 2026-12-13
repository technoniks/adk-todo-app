# FastAPI Todo App

A lightweight Todo application built with **FastAPI**, **SQLite**, and a clean **vanilla JavaScript** Web UI.

## Features

- **Full CRUD API**: Create, list, retrieve, update, and delete todo items.
- **Toggle Completion**: Quick `PATCH /todos/{id}/toggle` endpoint to flip task status.
- **SQLite Database Persistence**: Stores data in an SQLite database, configured via the `DB_PATH` environment variable (defaults to `todos.db`).
- **Modern Web UI**: Responsive, framework-free single-page application served from `GET /`.
- **Isolated Testing**: Comprehensive pytest suite using FastAPI `TestClient` with temporary databases per test run.

## API Endpoints

- `GET /`: Serve the Web UI (`static/index.html`)
- `GET /todos`: List all todos
- `POST /todos`: Create a new todo item
- `GET /todos/{id}`: Get a specific todo by ID
- `PUT /todos/{id}`: Update a todo item (title, description, completed)
- `DELETE /todos/{id}`: Delete a todo item
- `PATCH /todos/{id}/toggle`: Toggle completed status of a todo item

## Setup

1. Clone the repository and navigate into the project folder:
   ```bash
   cd workspace
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

Start the application using Uvicorn:
```bash
uvicorn app:app --reload --port 8001
```
Open your browser and navigate to `http://127.0.0.1:8001` to use the Web UI.

## Running the Tests

Run the test suite with pytest:
```bash
pytest -v
```
