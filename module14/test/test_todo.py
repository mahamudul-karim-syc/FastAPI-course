from test.test_main import client
from main import app
from fastapi import status
from router.auth import get_current_user
from models import Todos
from database import Sessionlocal

def overrides_get_current_user():
    return{
        'user_id':'1',
        'username':'todouser'
    }
def test_todo():
    db=Sessionlocal()
    db.query(Todos).filter(Todos.id==99).delete()
    todo =Todos(
        id =99,
        title = 'testtodo',
        description = 'shoptodo',
        priority = 5,
        completed = True,
        owner_id = 1
    )
    db.add(todo)
    db.commit()
app.dependency_overrides[get_current_user]= overrides_get_current_user

def test_read_todos():
    response=client.get('/')
    assert response.status_code==status.HTTP_200_OK
    
def test_get_spancific_read_data():
    response=client.get('/view/99')
    assert response.status_code==status.HTTP_200_OK
    
def test_create_todo():
    db=Sessionlocal()
    db.query(Todos).filter(Todos.id==0).delete()
    db.commit()
    
    request_data={
        "id": 0,
        "title": "string",
        "description": "string",
        "priority": 1,
        "completed": True
    }
    response=client.post('/create',json=request_data)
    assert response.status_code==status.HTTP_201_CREATED
    assert response.json()=={"massage":"to do create successfully"}
    
    
def test_update_todo():
   
    request_data={
        "title": "string", 
    }
    response=client.put('/update/99',json=request_data)
    assert response.status_code==status.HTTP_200_OK
    assert response.json()=={"massage":"to do update successfully"}
    
def test_delete_todo():
   
    response=client.delete('/delete/99')
    assert response.status_code==status.HTTP_200_OK
    assert response.json()=={"massage":"to do delete successfully"}
    