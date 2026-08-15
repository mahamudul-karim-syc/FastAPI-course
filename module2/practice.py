from fastapi import FastAPI ,Path,HTTPException
import json
app=FastAPI()

def load_data():
    with open('practice.json','r') as f:
        data=json.load(f)
        return data
    
@app.get('/')
def hello():
    return "hello world"

@app.get('/about')
def about():
    return 'this is my project in student managment system'

@app.get('/view')
def view_stuent():
    data=load_data()
    return data

@app.get('/view/{student_id}')
def view_stuent_id(student_id : str=Path(...,description='student_id',example='001')):
    data=load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail="student not found") 
    