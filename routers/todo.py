from fastapi import APIRouter, Query, status, Path


from db.operations import (
    delete_todo,
    fetch_all_todos,
    fetch_todo_by_id,
    insert_todo,
    modify_todo,
)
from models import TodoModel

from db.db import db_dependency

router = APIRouter(prefix="/todo", tags=["todo"])


@router.get("/", response_model=list[TodoModel], description="Get all todos")
async def get_all_todos(
    db: db_dependency,
    skip: int = Query(ge=0, le=1000, default=0),
    limit: int = Query(ge=0, le=1000, default=10),
):
    todos = await fetch_all_todos(db, skip, limit)
    return todos


@router.get("/{id}", response_model=TodoModel, description="Get todo by id")
async def get_todo_by_id(
    db: db_dependency, id: str = Path(..., min_length=6, max_length=6)
):
    fetched_todo = await fetch_todo_by_id(id, db)
    return fetched_todo


@router.post(
    "/",
    response_model=TodoModel,
    description="Create todo",
    status_code=status.HTTP_201_CREATED,
)
async def create_todo(db: db_dependency, todo: TodoModel):
    created_todo = await insert_todo(todo, db)
    return created_todo


@router.put("/{id}", response_model=TodoModel, description="Update todo by id")
async def update_todo(
    db: db_dependency, todo: TodoModel, id: str = Path(..., min_length=6, max_length=6)
):
    updated_todo = await modify_todo(todo, db, todo_id=id)
    return updated_todo


@router.delete(
    "/{id}", status_code=status.HTTP_204_NO_CONTENT, description="Delete todo"
)
async def delete_todo_by_id(
    db: db_dependency, id: str = Path(..., min_length=6, max_length=6)
):
    await delete_todo(id, db)
