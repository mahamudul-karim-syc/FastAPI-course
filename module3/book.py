from fastapi import FastAPI,HTTPException,Path,Body,Query
import json

app=FastAPI()
def load_data():
  with open('book.json','r') as f:
    data=json.load(f)
    return data
def save_data(data):
    with open('book.json','w') as f:
        json.dump(data,f)
        
@app.get('/')
def hello():
  return 'welcome'
@app.get('/books')
def books():
  data =load_data()
  return data

@app.get('/books/{book_id}')
def books(book_id :int=Path(...,description='book_id diye serch koro ',example='1')):
  data =load_data()
  
  for book in data:
    
      if book['book_id']==book_id:
          return book
  raise HTTPException(status_code=404,detail='book not found')

@app.get('/books/sort')
def sort_books(book :str=Query(...,description='sort by pages ,rating')):
    valid_filed=["pages","rating"]
    if book not in valid_filed:
        raise HTTPException(status_code=404,detail=f'book not found{valid_filed}')
    data =load_data()
   
    sort_data=sorted(data,key=lambda x:x[book])
    return sort_data
    
       
      
@app.post('/create_books')
def create_books(library :list=Body()):
    data=load_data()
    data.extend(library)
    # data.append(library)
    save_data(data)
    raise HTTPException(status_code=201,detail='successfully books add library')

  
    
