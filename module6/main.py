# from fastapi import FastAPI
# import models
# from database import engine

# app=FastAPI()

# models.Base.metadata.create_all(bind=engine)



from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session 
from models import todos
from typing import Annotated
import models
from database import engine,Sessionlocal
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
app=FastAPI()
class todo(BaseModel):

    title :str
    description :str=Field(max_length=100)
    priority :int=Field(gt=0,lt=5)
    completed :bool
    
    

models.Base.metadata.create_all(bind=engine)

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_dependancy=Annotated[Session,Depends(get_db)]
    
@app.get('/')
def read_todos(db:db_dependancy):
    return db.query(todos).all()
    

@app.get('/view/{todos_id}')
def read_todos(db:db_dependancy,todos_id:int):
    spancific_db= db.query(todos).filter(todos.id==todos_id).first()
    
    if spancific_db is not None:
        return spancific_db
    else:
        raise HTTPException(status_code=404,detail="to do not found!")

    
@app.post('/create')
def create_todos(db:db_dependancy,new_todo:todo):
    todo_model=todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()
    return JSONResponse(status_code=201,content={'massage':'to do create successfully!'})

    



