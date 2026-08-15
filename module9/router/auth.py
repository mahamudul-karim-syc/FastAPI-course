from fastapi import FastAPI,APIRouter,Depends,HTTPException
from database import Sessionlocal
from typing import Annotated
from sqlalchemy.orm import Session 
from models import User_class
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import jwt
from datetime import timedelta,datetime,timezone
router=APIRouter()
class Create_User(BaseModel):
    email:str
    username:str
    fristname:str
    lestname:str
    password:str
    role:str
    
bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')
oAuth_bearer=OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY='31be39e9f0d724e37e6b7e65403753c9574949e0d0e7d1d93de50a44632b2ccf'
ALGORITHM='HS256'

# def authenticate_user(username,password,db):
#     user=db.query(User_class).filter(User_class.username==username).first()
#     if user is None:
#         return False
#     if bcrypt_context.verify(password,user.password):
#         return user
#     return False


# def token_user(username:str,user_id:int,expert=timedelta):
#     encode={'sub':username,'id':user_id}
#     exp=datetime.now(timezone.utc)+expert
#     encode.update({'exp':exp})
#     return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHM)


# def get_current_user(token:Annotated[str,Depends(oAuth_bearer)]):
#     try:
#         payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
#         username:str=payload.get('sub')
#         user_id:int=payload.get('id')
#         if username is None or user_id is None:
#             raise HTTPException(status_code=404,detail='user not found')
            
#         return {'username':username,'user_id':user_id}
#     except:
        
#          raise HTTPException(status_code=404,detail='user not found')

def authenticate_user(username,password,db):
    user=db.query(User_class).filter(User_class.username==username).first()
    if user is None:
        return False
    if bcrypt_context.verify(password,user.password):
        return user
    return False

def token_user(username:str,user_id=int,expert_delta=timedelta):
    
    encode={'sub':username,'id':user_id}
    excpt=datetime.now(timezone.utc) + expert_delta
    
    encode.update(excpt)
    
    return jwt.encode(encode,SECRET_KEY,algorithm=ALGORITHM)
    
    
def get_dearer(token:Annotated[OAuth2PasswordBearer,Depends(oAuth_bearer)]):
    
    payload=jwt.decode(token,SECRET_KEY,[ALGORITHM])
    
    user_name=payload.get('sub')
    user_id=payload.get('id')
    
    if user_name is None or user_id is None:
        raise HTTPException(status_code=404,detail='user not found')
    return {'username':user_name,'user_id':user_id}




def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
db_dapandancy=Annotated[Session,Depends(get_db)]

@router.post('/create_user')
def create_user(db:db_dapandancy,new_user:Create_User):
    user_modal=User_class (
       email=new_user.email,
       username=new_user.username,
       fristname=new_user.fristname,
       lestname=new_user.lestname,
       hash_password=bcrypt_context.hash(new_user.password),
       role=new_user.role 
   )
    db.add(user_modal)
    db.commit()
    return JSONResponse(status_code=201,content={'message':'create user successfully'})

@router.post('/login')
def login_user(db:db_dapandancy,from_data:Annotated[OAuth2PasswordRequestForm,Depends()]):
    user=authenticate_user(from_data.username,from_data.password,db)
    if not user :
    
        return 'filed authentacite '
    token=token_user(user.username,user.id,timedelta(minutes=30))
    return {'access_token':token,'token_type':'bearer'}
    