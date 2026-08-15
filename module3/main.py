from fastapi import FastAPI,Path,HTTPException,Query
import json
app=FastAPI()

def load_data():
    with open("main.json",'r') as f:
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
     
@app.get('/view/{student_id}')
def view_stuent(student_id :str=Path(...,description='student_id',example='S0001')):
    data=load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail='sutdent not found') 
    

# @app.get('/sort')
# def sort_by_student(sorted :str=Query(...,description='sort on this by age,class,roll,marks')):
#     valid_fields={"age","class","roll","math_mark","english_mark","science_mark"}
#     if sorted not in valid_fields:
#          raise HTTPException(status_code=404,detail=f'invalid fields ! select form {valid_fields}') 
#     data=load_data()
#     sorted_data=list(data.values())
#     sorted_data.sort(key=lambda x:x[sorted])
#     return sorted_data


@app.get('/sort')
def sort_by_student(sorted_by :str=Query(...,description='sort on this by age,class,roll,marks'),
                    order :str=Query(description='chouse your order by asc or desc')):
    valid_fields={"age","class","roll","math_mark","english_mark","science_mark"}
    if sorted_by not in valid_fields:
         raise HTTPException(status_code=404,detail=f'invalid fields ! select form {valid_fields}') 
     
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=404,detail='choose betwen asc or desc') 
    data=load_data()
    if order=='asc':
        sorted_data=list(data.values())
        sorted_data.sort(key=lambda x:x[sorted_by])
        return sorted_data
    else:
        sorted_data=list(data.values())
        sorted_data.sort(key=lambda x:x[sorted_by],reverse=True)
        return sorted_data
        
            
