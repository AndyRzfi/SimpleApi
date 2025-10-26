from fastapi import FastAPI
from config.db import SessionDep, create_db_and_tables

app = FastAPI()

create_db_and_tables()

todos: list[dict] = [
    {'id': 1, 'name': 'Sports', 'description': 'Go to the gym'},
    {'id': 2, 'name': 'Read', 'description': 'Read 10 pages'},
    {'id': 3, 'name': 'Shop', 'description': 'Go shopping'},
    {'id': 4, 'name': 'Study', 'description': 'Meditate 20 mins'},
]

@app.get("/todos/{id}")
def get_todo(id: int) -> dict:
    found_todo: dict | None = [todo for todo in todos if todo['id'] == id][0]
    return found_todo

@app.get("/todos")
def get_todos(first_n: int = None) -> list[dict]:
    if first_n is None:
        return todos
    return todos[:first_n]

@app.post("/todos")
def create_todo(todo: dict) -> dict:
    new_todo_id = len(todos) + 1

    new_todo = {
        'id': new_todo_id,
        'name': todo.get('name'),
        'description': todo.get('description'),
    }
    todos.append(new_todo)
    return new_todo

@app.put("/todos/{id}")
def update_todo(id: int, updated_todo: dict) -> dict:
    found_todo = [todo for todo in todos if todo['id'] == id][0]
    if found_todo:
        todos[id] = updated_todo
    return {'result': 'todo not found'}
