# routers/todo.py - This file defines the API endpoints related to todo items.
# It includes CRUD operations for todos with user authentication and authorization.

from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends,Path,APIRouter,HTTPException
from models import Todos
from database import SessionLocal

from pydantic import BaseModel,Field
from starlette import status

from .auth import get_current_user

from fastapi import Request,status
from starlette.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory='templates')

# Create a FastAPI router for todo endpoints
router = APIRouter(
    prefix="/todos",
    tags=["todos"],
)

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Define dependencies for database session and current user
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict,Depends(get_current_user)]

# Pydantic model to validate todo request data
class TodoRequest(BaseModel):
    title :str = Field(min_length=3)
    description: str = Field(min_length=3,max_length=100)
    priority : int = Field(gt =0,lt=6)
    complete : bool


def redirect_to_login():
    redirect_response = RedirectResponse(url='/auth/login-page',status_code=status.HTTP_302_FOUND)
    redirect_response.delete_cookie(key='access_token')
    return redirect_response

### Pages ###
@router.get('/todo-page')
async def render_todo_page(request:Request,db:db_dependency):
    try:
        user = await get_current_user(request.cookies.get('access_token'))
        
        if user is None:
            return redirect_to_login()
        todos = db.query(Todos).filter(Todos.owner_id==user.get('id')).all()
        print(todos)
        return templates.TemplateResponse('todo.html',{'request':request,'todos':todos,'user':user})

    except:
        return redirect_to_login()


@router.get('/add-todo-page')
async def render_todo_page(request:Request):
    try:
        user = await get_current_user(request.cookies.get('access_token'))
        if user is None:
            return redirect_to_login()
        return templates.TemplateResponse('add-todo.html',{'request':request,'user':user})

    except:
        return redirect_to_login()

@router.get('/edit-todo-page/{todo_id}')
async def render_todo_page(request:Request,todo_id:int,db:db_dependency):
    try:
        user = await get_current_user(request.cookies.get('access_token'))
        if user is None:
            return redirect_to_login()

        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        return templates.TemplateResponse('edit-todo.html',{'request':request,'user':user,'todo':todo})

    except:
        return redirect_to_login()


### Endpoint ###
# Endpoint to get all todos for the current user
@router.get('/',status_code=status.HTTP_200_OK)
async def read_all(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401,detail='Unauthorized')

    # Query todos owned by the current user
    return db.query(Todos).filter(Todos.owner_id==user.get('id')).all()


# Endpoint to get a specific todo by id for the current user
@router.get('/to_do/{to_id}',status_code=status.HTTP_200_OK)
async def read_to_do(user:user_dependency,db:db_dependency,to_id:int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Unauthorized')

    # Query the todo by id and owner id
    to_do_model = db.query(Todos).filter(Todos.id==to_id)\
        .filter(Todos.owner_id==user.get('id')).first()
    
    if to_do_model is not None:
        return to_do_model
    # Raise 404 if todo not found
    raise HTTPException(status_code=404,detail='TO Do not Found')

# Endpoint to create a new todo for the current user
@router.post('/todo',status_code=status.HTTP_201_CREATED)
async def create_todo(user:user_dependency,db: db_dependency,todo_request:TodoRequest):
    # Create a new todo model instance with the request data and owner id
    todo_model = Todos(**todo_request.model_dump(),owner_id=user.get('id'))

    if user is None:
        raise HTTPException(status_code=401,detail='Unauthorized')

    # Add and commit the new todo to the database
    db.add(todo_model)
    db.commit()

# Endpoint to update an existing todo by id for the current user
@router.put('/todo/{todo_id}',status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user:user_dependency,db:db_dependency,todo_request:TodoRequest,todo_id:int= Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Unauthorized')

    # Query the todo by id and owner id
    todo_model = db.query(Todos).filter(Todos.id ==todo_id)\
        .filter(Todos.owner_id==user.get('id')).first()
    
    if todo_model is None:
        raise HTTPException(status_code=404,detail='To Do not found')
    
    # Update the todo fields with the request data
    todo_model.title =todo_request.title
    todo_model.description =todo_request.description
    todo_model.priority =todo_request.priority
    todo_model.complete =todo_request.complete

    # Add and commit the updated todo to the database
    db.add(todo_model)
    db.commit()

# Endpoint to delete a todo by id for the current user
@router.delete('/todo/{todo_id}',status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user:user_dependency,db:db_dependency,todo_id:int=Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401,detail='Unauthorized')

    # Query the todo by id and owner id
    todo_model = db.query(Todos).filter(Todos.id == todo_id)\
        .filter(Todos.owner_id==user.get('id')).first()

    if todo_model is None:
        raise HTTPException(status_code=404,detail='ToDo not found')
    
    # Delete the todo from the database
    db.query(Todos).filter(Todos.id == todo_id).delete()
    db.commit()

