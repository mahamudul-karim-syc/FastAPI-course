from fastapi import FastAPI,Path,HTTPException,Query,Body
import json
from pydantic import BaseModel,Field
from typing import Annotated
from fastapi.responses import JSONResponse
app=FastAPI()
class Student(BaseModel):
    id:Annotated[str,Field(...,description='student id',example='S001')]
    name:Annotated[str,Field(...,description='student Name')]
    age:Annotated[int,Field(...,gt=0,lt=100,description='student age',example='12')]
    student_class:Annotated[int,Field(...,gt=1,lt=13)]
    roll:Annotated[int,Field(...,gt=0,lt=100)]
    math_mark:Annotated[int,Field(...,gt=0,lt=101)]
    english_mark:Annotated[int,Field(...,gt=0,lt=101)]
    science_mark:Annotated[int,Field(...,gt=0,lt=101)]
    phone:Annotated[int,Field(...,example='01500000000')]
def load_data():
    with open('student.json','r') as f:
        data =json.load(f)
        return data
def save_data(data):
    with open('student.json','w') as f:
        json.dump(data,f)
@app.get('/')
def hello():
    return 'welcome'
@app.get('/about')
def about():
    return 'this is my student managment system project'
@app.get('/view')
def viewstudent():
    data=load_data()
    return data
@app.get('/view/{student_id}')
def viewstudent(student_id:str=Path(...,description='student id',example='S001')):
    data=load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail='student not found')
    
# @app.get('/sort')
# def sortstudent(sorted:str=Query(...,description='student sort age class mark roll')):
#     valid_field=[  "age","class","roll","math_mark","english_mark","science_mark"]
#     if sorted not in valid_field:
#           raise HTTPException(status_code=404,detail=f'student not found{valid_field}')
#     data=load_data()
#     sort_data=list(data.values())
#     sort_data.sort(key=lambda x:x[sorted])
#     return sort_data

@app.get('/sort')
def sortstudent(sorted:str=Query(...,description='student sort age student_class mark roll'),
                order:str=Query('asc',description='sorted by order asc or desc')):
    valid_field=[  "age","student_class","roll","math_mark","english_mark","science_mark"]
    if sorted not in valid_field:
          raise HTTPException(status_code=404,detail=f'student not found{valid_field}')
    if order==['asc','desc']:
        raise HTTPException(status_code=404,detail='chouse your sort asc or desc')
    
    data=load_data()
    if order=='asc':
        sort_data=list(data.values())
        sort_data.sort(key=lambda x:x[sorted])
        return sort_data
    else:
        sort_data=list(data.values())
        sort_data.sort(key=lambda x:x[sorted],reverse=True)
        return sort_data  
      
# @app.post('/create')
# def create_student(student :dict=Body()):
#     data=load_data()
#     student_id=student['id']
#     data[student_id]=student
#     del data[student_id]['id']
#     save_data(data)
#     return'seccessfully create student'

@app.post('/create')
def create_student(student: Student):
   
    data=load_data()
    if student.id in data:
           raise HTTPException(status_code=400,detail='student alrady exits')
    data[student.id]=student.model_dump(exclude=['id'])
    save_data(data)
    return JSONResponse(status_code=201,content='massage :student create successfully')
    