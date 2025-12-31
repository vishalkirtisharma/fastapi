# routers/admin.py - This file defines the API endpoints related to admin operations.
# It includes endpoints for reading all todos and deleting todos with admin authorization.

from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends,Path,APIRouter,HTTPException
from models import Todos
from database import SessionLocal

from pydantic import BaseModel,Field
from starlette import status

from .auth import get_current_user

# Create a FastAPI router for admin endpoints with prefix '/admin'
router = APIRouter(prefix='/admin',
                   tags=['Admin'])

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

# Endpoint to get all todos (admin only)
@router.get('/todos',status_code=status.HTTP_200_OK)
async def read_all(user:user_dependency,db:db_dependency):
    # Check if user is authenticated and has admin role
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401,detail='Authentication Failed')
    
    # Return all todos from the database
    return db.query(Todos).all()

# Endpoint to delete a todo by id (admin only)
@router.delete('/todos/{todos_id}',status_code=status.HTTP_204_NO_CONTENT)
async def delete_todos(user:user_dependency,db:db_dependency,todos_id:int):
    # Check if user is authenticated and has admin role
    if user is None or user.get('user_role') != 'admin':
        raise HTTPException(status_code=401,detail='Authentication Failed')

    # Query the todo by id
    todo_model=db.query(Todos).filter(Todos.id==todos_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail='Todo not found')
    
    # Delete the todo from the database
    db.query(Todos).filter(Todos.id==todos_id).delete()
    db.commit()
