from fastapi import FastAPI,Path,HTTPException
import json
app=FastAPI()

def load_data():
    with open("student.json",'r') as f:
        data=json.load(f)
        return data

@app.get('/')
def hello():
    return 'hello project'

@app.get('/about')
def about():
    return 'this is my project in student managment system'


@app.get('/view')
def view_stuent():
    data=load_data()
    return data
    
    #id diya serch korle studnet information pabo
# @app.get('/view/{student_id}')
# def view_stuent(student_id :str):
#     data=load_data()
#     if student_id in data:
        
#         return data[student_id]
#     else:
#         return 'sutdent not found'
    
    # path relajson
# @app.get('/view/{student_id}')
# def view_stuent(student_id :str=Path(...,description='student_id',example='S0001')):
#     data=load_data()
#     if student_id in data:
        
#         return data[student_id]
#     else:
#         return 'sutdent not found'
    
    #http exception ai ta diye korbo
@app.get('/view/{student_id}')
def view_stuent(student_id :str=Path(...,description='student_id',example='S0001')):
    data=load_data()
    if student_id in data:
        
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail='sutdent not found') 