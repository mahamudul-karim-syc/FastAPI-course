from fastapi import FastAPI,Path,HTTPException,Query,Body
import json
app=FastAPI()

def load_data():
  with open('practice.json','r') as f:
    data=json.load(f)
    return data
def save_data(data):
  with open('practice.json','w') as f:
    json.dump(data,f)
    
    
  
@app.get('/')
def hello():
  return 'welcome'

@app.get('/about')
def about():
  return 'this is my project in student managment system'

@app.get('/view')
def view_studnet():
  data=load_data()
  return data

@app.get('/view/{student_id}')
def view_studnet(student_id :str=Path(...,description='student_id' ,example='S0001')):
  data=load_data()
  if student_id in data:
    return data[student_id]
  else:
    raise HTTPException(status_code=404,detail= 'student not found!')
  
# @app.get('/sort')
# def sort_student(sorted_by : str=Query(...,description='student data sorded by age,class,roll,mark')):
  
#   invalid_filed=[ "age","class","roll","math_mark","english_mark","science_mark"]
  
#   if sorted_by not in invalid_filed:
#     raise HTTPException(status_code=404,detail= f'invalid filed !{invalid_filed}')
  
#   data =load_data()
  
#   sorted_data=list(data.values())
#   sorted_data.sort(key= lambda x:x[sorted_by])
  
#   return sorted_data
 
@app.get('/sort')
def sort_student(sorted_by : str=Query(...,description='student data sorded by age,class,roll,mark'),
                 order :str=Query('asc',description='chouse sort data asc or desc')):
  
  invalid_filed=[ "age","class","roll","math_mark","english_mark","science_mark"]
  
  if sorted_by not in invalid_filed:
    raise HTTPException(status_code=404,detail= f'invalid filed !{invalid_filed}')
  if order not in ['asc','desc']:
     raise HTTPException(status_code=404,detail= 'chouse betwon asc or desc')
  
  data =load_data()
 
@app.post('/create')
def create_student(student :dict=Body()):
  data=load_data()
  student_data=student['id']
  data[student_data]=student
  del data[student_data]['id']
  save_data(data)
  return'create student sueccsfully'