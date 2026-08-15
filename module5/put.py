from fastapi import FastAPI,HTTPException,Path
import json
from pydantic import BaseModel,Field
from typing import Annotated,Optional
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

class StudentUpdate(BaseModel):
        
        name:Annotated[Optional[str],Field(default=None)]
        age:Annotated[Optional[int],Field(default=None)]
        student_class:Annotated[Optional[int],Field(default=None)]
        roll: Annotated[Optional[int],Field(default=None)]
        math_mark:Annotated[Optional[int],Field(default=None)]
        english_mark: Annotated[Optional[int],Field(default=None)]
        science_mark : Annotated[Optional[int],Field(default=None)]
        phone: Annotated[Optional[int],Field(default=None)]
        
def load_data():
    with open('put.json','r') as f:
        data=json.load(f)
        return data
def save_data(data):
    with open('put.json','w') as f:
        json.dump(data,f)

@app.get('/')
def hello():
    return 'welcome this project'

@app.put('/edite')
def update_student(student_id:str ,student:StudentUpdate):
    data=load_data()
    if student_id not in data:
        raise HTTPException(status_code=404,detail='student not found')
        
    data[student_id].update(student.model_dump(exclude_unset=True))
    save_data(data)
    return JSONResponse(status_code=200,content='massage update successfully')

    