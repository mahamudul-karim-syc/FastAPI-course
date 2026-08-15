from fastapi import FastAPI,HTTPException
import json
from pydantic import BaseModel,Field
from typing import Annotated
from fastapi.responses import JSONResponse
app=FastAPI()
class Student(BaseModel):
        id:Annotated[str,Field(...,description='Student id',example='S001')]
        name:Annotated[str,Field(...,description='Student Name')]
        age:Annotated[int,Field(...,gt=0,lt=50)]
        student_class:Annotated[int,Field(...,gt=0,lt=13)]
        roll: Annotated[int,Field(...,gt=0,lt=100)]
        math_mark:Annotated[int,Field(...,gt=0,lt=101)]
        english_mark: Annotated[int,Field(...,gt=0,lt=101)]
        science_mark : Annotated[int,Field(...,gt=0,lt=101)]
        phone: Annotated[str,Field(...,example='01500000000')]
def load_data():
    with open('post.json','r') as f:
        data=json.load(f)
        return data
def save_data(data):
    with open('post.json','w') as f:
        json.dump(data,f)
      
def hello():
    return 'welcome this project'
@app.post('/create')
def create(student:Student):
    data=load_data()
    if student.id in data:
        raise HTTPException(status_code=400,detail='Student alrady exites')
    data[student.id]=student.model_dump(exclude=['id'])
    save_data(data)
    return JSONResponse(status_code=201,content='Massage:Successfully create Student')

    