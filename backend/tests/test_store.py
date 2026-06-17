from app import store


def test_list_todos_by_status_filters_correctly():
    all_todos = store.list_todos_by_status()
    assert len(all_todos) >= 3

    active = store.list_todos_by_status("active")
    assert all(t["status"] == "active" for t in active)

    draft = store.list_todos_by_status("draft")
    assert all(t["status"] == "draft" for t in draft)


def test_create_update_delete_todo_flow():
    created = store.create_todo({
        "title": "Test todo",
        "description": "Testing create/update/delete",
        "status": "active",
    })
    todo_id = created["id"]

    fetched = store.get_todo(todo_id)
    assert fetched is not None
    assert fetched["title"] == "Test todo"

    updated = store.update_todo(todo_id, {"status": "completed"})
    assert updated is not None
    assert updated["status"] == "completed"

    deleted = store.delete_todo(todo_id)
    assert deleted is True
    assert store.get_todo(todo_id) is None
