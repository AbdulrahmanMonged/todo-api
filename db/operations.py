from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession


from db.models import Todo
from models import TodoModel


async def insert_todo(todo_model: TodoModel, db: AsyncSession):
    try:
        new_todo_model = Todo(
            title=todo_model.title,
            description=todo_model.description,
            tags=todo_model.tags,
        )
        db.add(new_todo_model)
        await db.commit()
        await db.refresh(new_todo_model)
        return new_todo_model
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="A todo with the same id Exist.",
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error has occurred during creating a todo.",
        )


async def fetch_todo_by_id(id: str, db: AsyncSession):
    res = await db.scalars(select(Todo).where(Todo.id == id))
    todo = res.one_or_none()
    if todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Todo was not found."
        )
    return todo


async def fetch_all_todos(db: AsyncSession, skip: int, limit: int):
    stmnt = await db.scalars(select(Todo).offset(skip).limit(limit))
    todos = stmnt.all()
    return todos


async def delete_todo(id: str, db: AsyncSession):
    try:
        fetched_todo = await fetch_todo_by_id(id, db)
        await db.delete(fetched_todo)
        await db.commit()

    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Couldn't delete todo",
        )


async def modify_todo(todo: TodoModel, db: AsyncSession, todo_id: str):
    try:
        fetched_todo = await fetch_todo_by_id(todo_id, db)
        fetched_todo.title = todo.title
        fetched_todo.description = todo.description
        fetched_todo.tags = todo.tags
        fetched_todo.updatedAt = datetime.now(timezone.utc)
        await db.commit()
        await db.refresh(fetched_todo)
        return fetched_todo

    except HTTPException as e:
        raise e

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error has occurred during updating todo",
        )
