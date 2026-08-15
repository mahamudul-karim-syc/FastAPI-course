from fastapi import FastAPI,APIRouter
from models import User_class
from pydantic import BaseModel
from passlib.context import CryptContext
router=APIRouter()
class Create_User(BaseModel):
    email:str
    username:str
    fristname:str
    lestname:str
    password:str
    role:str
    
bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')


@router.post('/create_user')
def create_user(new_user:Create_User):
    user_modal=User_class (
       email=new_user.email,
       username=new_user.username,
       fristname=new_user.fristname,
       lestname=new_user.lestname,
       password=bcrypt_context.hash(new_user.password),
       role=new_user.role
   )


