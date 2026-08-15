from fastapi import FastAPI,Query,HTTPException
import json

app=FastAPI()
def load_data():
    with open('practice.json','r') as f:
        data=json.load(f)
        return data
@app.get('/')
def hello():
    return 'welcome'

@app.get('/sort')
def sort_student(sorted :str=Query(...,description='sort in student age roll,class,marik')
                 ,order :str=Query('asc',description='chouse sort asc or desc')):
    valid_filed=["age",
        "class",
        "roll",
        "math_mark",
        "english_mark",
        "science_mark"]
    if sorted not in valid_filed:
        raise HTTPException(status_code=404,detail=f'invalid filed !{valid_filed}')
    if order not in ['asc','desc']:
         raise HTTPException(status_code=404,detail=f'chouse asc or desc')
    data=load_data()
   # #type 1 in order
   # sort_order=True if order=='desc' else False
    # sort_data=list(data.values())
    # sort_data.sort(key= lambda x:x[sorted], reverse=sort_order)
    # return sort_data
##type 2
    if order=='asc':
        sort_data=list(data.values())
        sort_data.sort(key= lambda x:x[sorted] )
        return sort_data
    else:
        sort_data=list(data.values())
        sort_data.sort(key= lambda x:x[sorted] ,reverse=True)
        return sort_data
        
