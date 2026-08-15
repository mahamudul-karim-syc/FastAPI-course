from fastapi import FastAPI,Depends,HTTPException
import models
from models import todos
from database import engine,Sessionlocal
from typing import Annotated
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field

app=FastAPI()

class practice(BaseModel):
   
    title:str
    description:str=Field(max_length=100)
    property:int=Field(gt=1,lt=5)
    coleted:bool
        
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_depandancy=Annotated[Session,Depends(get_db)]
        
@app.get('/')
def read_todos(db:db_depandancy):
    return db.query(todos).all()

@app.get('/view/{todos_id}')
def read_todos(db:db_depandancy,todos_id:int):
    spnce = db.query(todos).filter(todos.id == todos_id).first()
    if spnce is not None:
        return spnce
    else:
        raise HTTPException(status_code=404,detail='student not found')
    
@app.post('/create')
def read_todos(db:db_depandancy,newpractice:practice):
    practice_model=todos(**newpractice.model_dump())
    db.add(practice_model)
    db.commit()
    return JSONResponse(status_code=201,content={'massage':'todo create successfully!'})
    