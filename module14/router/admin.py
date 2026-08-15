from fastapi import FastAPI,APIRouter,Depends,HTTPException
from database import Sessionlocal
from typing import Annotated
from sqlalchemy.orm import Session 
from fastapi.responses import JSONResponse
from router.auth import get_current_user
from  models import Todos,User_class
router=APIRouter()

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_dapandancy=Annotated[Session,Depends(get_db)]
user_dapandancy=Annotated[dict,Depends(get_current_user)]


@router.get('/admin/todo')
def read_all(user:user_dapandancy,db:db_dapandancy):
    if user is None or user.get('role') != 'admin':
        raise HTTPException(status_code=401,detail='filed autheraizration dontuser only admin ')
    
    return  db.query(Todos).all()


@router.delete('/admin/delete/{todo_id}')
def delete_data(user:user_dapandancy,db:db_dapandancy,todo_id:int):
    if user is None or user.get('role') != 'admin':
        raise HTTPException(status_code=401,detail='filed autheraizration')
        
    
    delete_todo=  db.query(Todos).filter(Todos.id==todo_id).first()
    if delete_todo is  None:
        raise HTTPException(status_code=404,detail='Student not found!')

    db.query(Todos).filter(Todos.id==todo_id).delete()
    db.commit()
    return JSONResponse(status_code=201,content={"massage":"to do delete successfully"})
