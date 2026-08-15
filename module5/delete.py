from fastapi import FastAPI,HTTPException
import json
from pydantic import BaseModel,Field
from typing import Annotated,Optional
from fastapi.responses import JSONResponse
app=FastAPI()
def load_data():
    with open('delete.json','r') as f:
        data=json.load(f)
        return data
    
def save_data(data):
    with open('delete.json','w') as f:
        json.dump(data,f)

class Student(BaseModel):
    id:Annotated[str,Field(...,description='student id',example='S001')]
    name: Annotated[str,Field(...,description='student Name')]
    age:  Annotated[int,Field(...,gt=0,lt=100)]
    student_class:Annotated[int,Field(...,gt=0,lt=13)] 
    roll: Annotated[int,Field(...,gt=0,lt=100)]
    math_mark: Annotated[int,Field(...,gt=0,lt=101)]
    english_mark:Annotated[int,Field(...,gt=0,lt=101)]
    science_mark:Annotated[int,Field(...,gt=0,lt=101)]
    phone: Annotated[str,Field(...,example='01700000000')]

class StudentUpdate(BaseModel):
   
    name: Annotated[Optional[str],Field(default=None) ]
    age:  Annotated[Optional[int],Field(default=None) ]
    student_class: Annotated[Optional[int],Field(default=None) ]
    roll:  Annotated[Optional[int],Field(default=None) ]
    math_mark:  Annotated[Optional[int],Field(default=None) ]
    english_mark: Annotated[Optional[int],Field(default=None) ]
    science_mark: Annotated[Optional[int],Field(default=None) ]
    phone:  Annotated[Optional[str],Field(default=None) ]


@app.get('/')
def hello():
    return 'weclome this project'

# @app.post('/create')
# def create_student(student:dict=(Body())):
#     data=load_data()
#     student_id=student['id']
#     data[student_id]=student
#     del data[student_id]['id']
#     save_data(data)
#     return 'successfully create student'


@app.post('/create')
def create_student(student:Student):
    data=load_data()
    if student.id in data:
        raise HTTPException(status_code=400,detail='student alrady exits')
    
    data[student.id]=student.model_dump(exclude=['id'])
  
    save_data(data)
    return JSONResponse(status_code=201,content={'massage':'successfully create student'}) 

@app.put('/update/{student_id}')
def update_student(student_id:str,student:StudentUpdate):
    data=load_data()
    if student_id not in data:
        raise HTTPException(status_code=404,detail='student not found')
    
   # data[student_id].update(student.model_dump(exclude_unset=True))
    data[student_id].update(student.model_dump(exclude_unset=True))

  
    save_data(data)
    return JSONResponse(status_code=200,content={'massage':'successfully update student'}) 

@app.delete('/delete/{student_id}')
def update_student(student_id:str):
    data=load_data()
    if student_id not in data:
        raise HTTPException(status_code=404,detail='student not found')
    del data[student_id]
    save_data(data)
    return JSONResponse(status_code=200,content={'massage':'successfully delete student'}) 
