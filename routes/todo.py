from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status

from schemas.todo import Todo, TodoCreate, TodoUpdate
from database.config import get_db
from database.orm import TodoDb

router = APIRouter(prefix='/todo', tags=['todo'])


@router.post('/', response_model=Todo, status_code=status.HTTP_201_CREATED, summary='Create a todo')
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    todo = TodoDb.create(db, **todo.model_dump())
    return todo


@router.get('/{todo_id}', response_model=Todo, summary='Get a todo')
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = TodoDb.get(db, todo_id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Todo with ID {todo_id} not found")
    return todo


@router.get('/', response_model=List[Todo], summary='Get all todos')
def read_todos(db: Session = Depends(get_db)):
    return TodoDb.all(db)


@router.put('/{todo_id}', response_model=Todo)
def update_todo(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    existing_todo = TodoDb.get(db, todo_id)
    if not existing_todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Todo with ID {todo_id} not found")
    return TodoDb.update(db, todo_id, **todo.model_dump())


@router.delete('/{todo_id}')
def delete_todo_endpoint(todo_id: int, db: Session = Depends(get_db)):
    existing_todo = TodoDb.get(db, todo_id)
    if not existing_todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Todo with ID {todo_id} not found")
    return TodoDb.delete(db, todo_id)