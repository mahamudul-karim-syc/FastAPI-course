from fastapi import FastAPI,HTTPException,Path
import json

app=FastAPI()
def load_data():
  with open('practice.json','r') as f:
    data=json.load(f)
    return data

@app.get('/')
def hello():
  return 'welcome'
@app.get('/books')
def books():
  data =load_data()
  return data

# @app.get('/books/{book_id}')
# def books(book_id :str=Path(...,description='book_id diye serch koro ',example='1')):
#   data =load_data()
#   if book_id in data:
#     return data[book_id]
#   else:
#     raise HTTPException(status_code=404,detail='book not found')
  
    
