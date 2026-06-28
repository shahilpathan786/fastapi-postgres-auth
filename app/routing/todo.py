from fastapi import APIRouter
from app.model.todo import CreateTodo
from pydantic import BaseModel
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.database.schema.todo_schema import TodoSchema
from sqlalchemy import select

from app.routing.dependencies import authenicate_user



router = APIRouter(prefix="/todo" , dependencies=[Depends(authenicate_user)])




@router.get("/")
def index(db : Annotated[Session , Depends(get_db)]):
    stmt = select(TodoSchema.id , TodoSchema.content , TodoSchema.is_completed)
    todos = db.execute(stmt).mappings().all()
    return {"message" : "hello" , "params" : todos}
# model_dump is used to make the data looko like json format in the waiting area
# by db.query(Todoschema).all give all the information in data but if we want a certain information then we use select function of swlalechmy
# here we use mapping to cinvert it into json because select give data in tuple and maaping by sqlalchemy convert it into json automatically.

@router.get("/{id}")
def bhoot(id : int , db : Annotated[Session , Depends(get_db)]):
    todos = db.query(TodoSchema).filter(TodoSchema.id == id).first()
    return {"message" : "Hello world" , "data" : todos}


@router.post("/")
def hello(items : CreateTodo , db : Annotated[Session , Depends(get_db)]):
    todo = TodoSchema(content = items.content , is_completed = items.is_completed)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {"message" : "hello" , "params" : items.model_dump()}

@router.delete("/{id}")
def delete(id : int , db : Annotated[Session , Depends(get_db)]):
    todos = db.query(TodoSchema).filter(TodoSchema.id == id).first()
    if not todos :
        return {"message" : "todo not found"}
    
    db.delete(todos)
    db.commit()

    return {"mesaage" : "item got deleted"}

@router.put("/{id}")
def update(id: int, item: CreateTodo, db: Annotated[Session, Depends(get_db)]):
    todo = db.query(TodoSchema).filter(TodoSchema.id == id).first()
    if not todo:
        return {"message": "TODO item not found"}
    todo.content = item.content
    todo.is_completed = item.is_completed
    db.commit()
    return {"message": "TODO item updated successfully", "item": todo}