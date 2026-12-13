import os
import pytest
from fastapi.testclient import TestClient
from app import app


client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_test_db(tmp_path, monkeypatch):
    db_file = tmp_path / "test_todos.db"
    monkeypatch.setenv("DB_PATH", str(db_file))


def test_read_root_returns_html():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "<!DOCTYPE html>" in response.text
    assert "Todo App" in response.text


def test_list_todos_empty():

    response = client.get("/todos")
    assert response.status_code == 200
    assert response.json() == []


def test_create_todo():
    payload = {
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completed": False
    }
    response = client.post("/todos", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["completed"] is False


def test_list_todos_with_items():
    client.post("/todos", json={"title": "Task 1"})
    client.post("/todos", json={"title": "Task 2"})

    response = client.get("/todos")
    assert response.status_code == 200
    todos = response.json()
    assert len(todos) == 2
    assert todos[0]["title"] == "Task 1"
    assert todos[1]["title"] == "Task 2"


def test_get_todo_by_id():
    create_resp = client.post("/todos", json={"title": "Read book", "description": "Python FastAPI"})
    todo_id = create_resp.json()["id"]

    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Read book"

    response_not_found = client.get("/todos/999")
    assert response_not_found.status_code == 404
    assert response_not_found.json()["detail"] == "Todo not found"


def test_update_todo():
    create_resp = client.post("/todos", json={"title": "Old Title", "completed": False})
    todo_id = create_resp.json()["id"]

    update_payload = {"title": "New Title", "completed": True}
    response = client.put(f"/todos/{todo_id}", json=update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Title"
    assert data["completed"] is True

    # Test partial update
    response_partial = client.put(f"/todos/{todo_id}", json={"description": "Updated desc"})
    assert response_partial.status_code == 200
    assert response_partial.json()["description"] == "Updated desc"
    assert response_partial.json()["title"] == "New Title"

    response_not_found = client.put("/todos/999", json={"title": "Non-existent"})
    assert response_not_found.status_code == 404
    assert response_not_found.json()["detail"] == "Todo not found"


def test_delete_todo():
    create_resp = client.post("/todos", json={"title": "To be deleted"})
    todo_id = create_resp.json()["id"]

    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 204

    # Verify deleted
    get_resp = client.get(f"/todos/{todo_id}")
    assert get_resp.status_code == 404

    response_not_found = client.delete("/todos/999")
    assert response_not_found.status_code == 404
    assert response_not_found.json()["detail"] == "Todo not found"


def test_toggle_todo_both_directions():
    # Start with completed = False
    create_resp = client.post("/todos", json={"title": "Toggle test", "completed": False})
    todo_id = create_resp.json()["id"]

    # First toggle: False -> True
    resp1 = client.patch(f"/todos/{todo_id}/toggle")
    assert resp1.status_code == 200
    assert resp1.json()["completed"] is True

    # Second toggle: True -> False
    resp2 = client.patch(f"/todos/{todo_id}/toggle")
    assert resp2.status_code == 200
    assert resp2.json()["completed"] is False


def test_toggle_todo_not_found():
    response = client.patch("/todos/999/toggle")
    assert response.status_code == 404
    assert response.json()["detail"] == "Todo not found"
