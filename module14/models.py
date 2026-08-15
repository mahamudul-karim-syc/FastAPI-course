# from database import Base
# from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
# class Todos(Base):
#     __tablename__='todos'
#     id=Column(Integer,primary_key=True,index=True)
#     title=Column(String)
#     description=Column(String)
#     priority=Column(Integer)
#     completed =Column(Boolean,default=False)
#     owner_id=Column(Integer,ForeignKey('user_table.id'))
    
    
# class User_class(Base):
#     __tablename__='user_table'
#     id=Column(Integer,primary_key=True,index=True)
#     email=Column(String(100),unique=True)
#     username=Column(String,unique=True)
#     fristname=Column(String)
#     lestname=Column(String)
#     password=Column(String)
#     is_active=Column(Boolean,default=True)
#     role=Column(String)

from database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey


class Todos(Base):
    __tablename__ = 'todos'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    description = Column(String(200))
    priority = Column(Integer)
    completed = Column(Boolean, default=False)

    owner_id = Column(Integer, ForeignKey('user_table.id'))


class User_class(Base):
    __tablename__ = 'user_table'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(200), unique=True)
    username = Column(String(45), unique=True)
    firstname = Column(String(45))
    lastname = Column(String(45))
    password = Column(String(200))
    is_active = Column(Boolean, default=True)
    role = Column(String(45))
    phone_number=Column(String(20))
    age=Column(String(100))
    