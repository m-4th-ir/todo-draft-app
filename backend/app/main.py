from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, Literal, List

from . import store


class TodoBase(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
    status: Literal["active", "draft", "completed"] = "active"


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
    status: Literal["active", "draft"] = "active"


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    status: Optional[Literal["active", "draft", "completed"]] = None


class TodoOut(TodoBase):
    id: str
    created_at: str
    updated_at: str


app = FastAPI(title="Todo Draft App Backend", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/api/todos", response_model=List[TodoOut])
async def list_todos(status: Optional[Literal["active", "draft", "completed"]] = Query(None)):
    todos = store.list_todos_by_status(status=status)
    return todos


@app.post("/api/todos", response_model=TodoOut, status_code=201)
async def create_todo(payload: TodoCreate):
    data = payload.model_dump()
    todo = store.create_todo(data)
    return todo


@app.put("/api/todos/{todo_id}", response_model=TodoOut)
async def update_todo(todo_id: str, payload: TodoUpdate):
    data = {k: v for k, v in payload.model_dump().items() if v is not None}
    if not data:
        raise HTTPException(status_code=400, detail={
            "error": "validation_error",
            "message": "No fields provided for update",
            "detail": None,
        })

    updated = store.update_todo(todo_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail={
            "error": "not_found",
            "message": f"Todo with id {todo_id} does not exist",
            "detail": None,
        })
    return updated


@app.delete("/api/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: str):
    deleted = store.delete_todo(todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail={
            "error": "not_found",
            "message": f"Todo with id {todo_id} does not exist",
            "detail": None,
        })
    return None
