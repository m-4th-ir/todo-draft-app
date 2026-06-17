import uuid
from datetime import datetime
from typing import Dict, List, Optional


# In-memory store organised by resource type
store: Dict[str, Dict[str, dict]] = {
    "todos": {}
}


def _seed_store() -> None:
    """Populate the store with some initial todos for demo purposes."""
    if store["todos"]:
        return

    now = datetime.utcnow().isoformat()

    examples = [
        {
            "title": "Draft project outline",
            "description": "Rough outline for the Todo Draft App requirements.",
            "status": "draft",
        },
        {
            "title": "Implement FastAPI backend",
            "description": "Create endpoints and in-memory store for todos.",
            "status": "active",
        },
        {
            "title": "Review completed tasks",
            "description": "Go through completed todos and clean up.",
            "status": "completed",
        },
    ]

    for item in examples:
        todo_id = str(uuid.uuid4())
        store["todos"][todo_id] = {
            "id": todo_id,
            "title": item["title"],
            "description": item["description"],
            "status": item["status"],
            "created_at": now,
            "updated_at": now,
        }


_seed_store()


def list_todos_by_status(status: Optional[str] = None) -> List[dict]:
    """Return all todos, optionally filtered by status."""
    todos = list(store["todos"].values())
    if status is None:
        return todos
    return [t for t in todos if t.get("status") == status]


def get_todo(todo_id: str) -> Optional[dict]:
    return store["todos"].get(todo_id)


def create_todo(data: dict) -> dict:
    todo_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    todo = {
        "id": todo_id,
        "title": data["title"],
        "description": data.get("description"),
        "status": data.get("status", "active"),
        "created_at": now,
        "updated_at": now,
    }
    store["todos"][todo_id] = todo
    return todo


def update_todo(todo_id: str, data: dict) -> Optional[dict]:
    existing = store["todos"].get(todo_id)
    if not existing:
        return None

    # Only update provided fields
    if "title" in data and data["title"] is not None:
        existing["title"] = data["title"]
    if "description" in data:
        existing["description"] = data["description"]
    if "status" in data and data["status"] is not None:
        existing["status"] = data["status"]

    existing["updated_at"] = datetime.utcnow().isoformat()
    return existing


def delete_todo(todo_id: str) -> bool:
    if todo_id not in store["todos"]:
        return False
    del store["todos"][todo_id]
    return True
