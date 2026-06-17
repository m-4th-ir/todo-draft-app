from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_todos():
    response = client.get("/api/todos")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_draft_todo_and_filter():
    payload = {"title": "Draft via API", "description": "Saved as draft", "status": "draft"}
    create_resp = client.post("/api/todos", json=payload)
    assert create_resp.status_code == 201
    todo = create_resp.json()
    assert todo["status"] == "draft"

    list_resp = client.get("/api/todos", params={"status": "draft"})
    assert list_resp.status_code == 200
    drafts = list_resp.json()
    assert any(t["id"] == todo["id"] for t in drafts)


def test_update_and_delete_todo():
    create_resp = client.post("/api/todos", json={"title": "To update"})
    todo = create_resp.json()

    update_resp = client.put(f"/api/todos/{todo['id']}", json={"status": "completed"})
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["status"] == "completed"

    delete_resp = client.delete(f"/api/todos/{todo['id']}")
    assert delete_resp.status_code == 204

    not_found_resp = client.delete(f"/api/todos/{todo['id']}")
    assert not_found_resp.status_code == 404
