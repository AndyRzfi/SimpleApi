from fastapi import FastAPI, HTTPException
from sqlmodel import select
from config.db import SessionDep, create_db_and_tables, Todo
from datetime import datetime

app = FastAPI()

create_db_and_tables()

@app.get("/todos/{id}")
def get_todo(id: int, session: SessionDep) -> Todo:
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@app.get("/todos")
def get_todos(session: SessionDep) -> list[Todo]:
    heroes = session.exec(select(Todo)).all()
    return heroes

@app.post("/todos")
def create_todo(todo: Todo, session: SessionDep) -> Todo:
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@app.put("/todos/{id}")
def update_todo(id: int, todo: Todo, session: SessionDep) -> Todo:
    found_todo = session.get(Todo, id)

    if not found_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    found_todo.name = todo.name
    session.add(found_todo)
    return found_todo


@app.delete("/todos/{id}")
def delete_todo(id: int, session: SessionDep):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    session.delete(todo)
    session.commit()
    return {"ok": True}