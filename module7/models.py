from database import Base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
class Todos(Base):
    __tablename__='todos'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    description=Column(String)
    priority=Column(Integer)
    coleted=Column(Boolean,default=False)
    owner_id=Column(Integer,ForeignKey('user_table.id'))
    
    
class User_class(Base):
    __tablename__='user_table'
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,unique=True)
    username=Column(String,unique=True)
    fristname=Column(String)
    lestname=Column(String)
    password=Column(String)
    is_active=Column(Boolean,default=True)
    role=Column(String)
    