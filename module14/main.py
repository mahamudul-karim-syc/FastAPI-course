from fastapi import FastAPI,Depends,HTTPException
import models
from database import engine,Sessionlocal
from typing import Annotated,Optional
from sqlalchemy.orm import Session
from models import Todos,User_class
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse 
from router import auth, admin
from router.auth import get_current_user

app=FastAPI()

class Todo(BaseModel):
    id:int
    title:str
    description:str=Field(max_length=100)
    priority:int=Field(gt=0,lt=6)
    completed: bool
class Update_Todo(BaseModel):
    
    title:Optional[str]=Field(default=None)
    description:Optional[str]=Field(default=None,max_length=100)
    priority:Optional[int]=Field(default=None,gt=0,lt=6)
    completed:Optional[bool]=Field(default=None)
    
models.Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(admin.router)

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_dapandancy=Annotated[Session,Depends(get_db)]
user_dapandancy=Annotated[dict,Depends(get_current_user)]

@app.get('/')
def read_data(user:user_dapandancy,db:db_dapandancy):
    if user is None:
        raise HTTPException(status_code=401,detail='filed autheraizration')
    
    return  db.query(Todos).filter(Todos.owner_id==user.get('user_id')).all()


@app.get('/view/{todo_id}')
def spancific_read_data(user:user_dapandancy,db:db_dapandancy,todo_id:int):
    if user is None:
            raise HTTPException(status_code=401,detail='filed autheraizration')
        
    spancific_todo=  db.query(Todos).filter(Todos.owner_id==user.get('user_id')).filter(Todos.id==todo_id).first()
    if spancific_todo is not None:
        return spancific_todo
    else:
        raise HTTPException(status_code=404,detail='Student not found!')
    


@app.post('/create')
def create_todo(user:user_dapandancy,db:db_dapandancy,Todo_class:Todo):
    if user is None:
        raise HTTPException(status_code=401,detail='filed autheraizration')
    todo_modal= Todos(**Todo_class.model_dump(),owner_id=user.get('user_id'))
    db.add(todo_modal)
    db.commit()
    return JSONResponse(status_code=201,content={"massage":"to do create successfully"})

@app.put('/update/{todo_id}')
def update_data(user:user_dapandancy,db:db_dapandancy,todo_id:int,Update_Todo:Update_Todo):
    
    if user is None:
        raise HTTPException(status_code=401,detail='filed autheraizration')
    
    update_todo=  db.query(Todos).filter(Todos.owner_id==user.get('user_id')).filter(Todos.id==todo_id).first()
    if update_todo is None:
        raise HTTPException(status_code=404,detail='Student not found!')
    
    updata_data=Update_Todo.model_dump(exclude_unset=True)
    
    for key,values in updata_data.items():
        setattr(update_todo,key,values)
        
    db.commit()
    return JSONResponse(status_code=200,content={"massage":"to do update successfully"})

@app.delete('/delete/{todo_id}')
def delete_data(user:user_dapandancy,db:db_dapandancy,todo_id:int):
    if user is None:
        raise HTTPException(status_code=401,detail='filed autheraizration')
        
    
    delete_todo=  db.query(Todos).filter(Todos.owner_id==user.get('user_id')).filter(Todos.id==todo_id).first()
    if delete_todo is  None:
        raise HTTPException(status_code=404,detail='Student not found!')

    db.query(Todos).filter(Todos.owner_id==user.get('user_id')).filter(Todos.id==todo_id).delete()
    db.commit()
    return JSONResponse(status_code=200,content={"massage":"to do delete successfully"})


    
@app.get('/user')
def get_user(user:user_dapandancy,db:db_dapandancy):

    if user is None: 
        raise HTTPException(status_code=401, detail='Failed Authentication')
    
    return db.query(User_class).filter(User_class.id == user.get('id')).first()
