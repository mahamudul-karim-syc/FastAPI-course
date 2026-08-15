from fastapi import FastAPI,Depends,HTTPException
import models
from database import engine,Sessionlocal
from typing import Annotated,Optional
from sqlalchemy.orm import Session
from models import Todos
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse 
from router import auth
app=FastAPI()

class Todo(BaseModel):
    title:str
    description:str=Field(max_length=100)
    priority:int=Field(gt=0,lt=6)
    coleted:bool
    
class Update_Todo(BaseModel):
    
    title:Optional[str]=Field(default=None)
    description:Optional[str]=Field(default=None,max_length=100)
    priority:Optional[int]=Field(default=None,gt=0,lt=6)
    coleted:Optional[bool]=Field(default=None)
    
models.Base.metadata.create_all(bind=engine)
app.include_router(auth.router)

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_dapandancy=Annotated[Session,Depends(get_db)]

@app.get('/')
def read_data(db:db_dapandancy):
    return  db.query(Todos).all()

@app.get('/view/{todo_id}')
def spancific_read_data(db:db_dapandancy,todo_id:int):
    spancific_todo=  db.query(Todos).filter(Todos.id==todo_id).first()
    if spancific_todo is not None:
        return spancific_todo
    else:
        raise HTTPException(status_code=404,detail='Student not found!')
    


@app.post('/create')
def create_todo(db:db_dapandancy,Todo_class:Todo):
   todo_modal= Todos(**Todo_class.model_dump())
   db.add(todo_modal)
   db.commit()
   return JSONResponse(status_code=201,content={"massage":"to do create successfully"})

@app.put('/update/{todo_id}')
def update_data(db:db_dapandancy,todo_id:int,Update_Todo:Update_Todo):
    update_todo=  db.query(Todos).filter(Todos.id==todo_id).first()
    if update_todo is None:
        raise HTTPException(status_code=404,detail='Student not found!')
    
    updata_data=Update_Todo.model_dump(exclude_unset=True)
    
    for key,values in updata_data.items():
        setattr(update_todo,key,values)
        
    db.commit()
    return JSONResponse(status_code=201,content={"massage":"to do update successfully"})

@app.delete('/delete/{todo_id}')
def delete_data(db:db_dapandancy,todo_id:int):
    delete_todo=  db.query(Todos).filter(Todos.id==todo_id).first()
    if delete_todo is  None:
        raise HTTPException(status_code=404,detail='Student not found!')

    db.query(Todos).filter(Todos.id==todo_id).delete()
    db.commit()
    return JSONResponse(status_code=201,content={"massage":"to do delete successfully"})



