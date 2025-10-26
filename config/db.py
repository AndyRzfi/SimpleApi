from typing import Annotated
from fastapi import Depends
from sqlmodel import Session, create_engine, SQLModel, Field
from datetime import datetime

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

class Todo(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str = Field(index=True)
    iat: datetime = Field(default=datetime.now())

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]