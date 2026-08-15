from fastapi import FastAPI,Path,HTTPException,Body
import json
app=FastAPI()

def load_data():
    with open('main.json','r') as f:
        data=json.load(f)
        return data
def save_data(data):
    with open('main.json','w') as f:
        json.dump(data,f)

@app.get('/')
def hello():
    return 'welcome'
@app.get('/about')
def about():
    return"this is my project"

@app.get('/view')
def view_student():
    data=load_data()
    return data

@app.get('/view/{student_id}')
def view_student(student_id :str=Path(...,description='student id',example='S0001')):
    data=load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail='student not found!') 

@app.post('/create')
def create_student(student :dict=Body()):
    data =load_data()
    student_id=student['id']
    data[student_id]=student
    del data[student_id]['id']
    save_data(data)
    return 'suscessfully create student'