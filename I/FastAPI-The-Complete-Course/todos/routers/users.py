# routers/users.py - This file defines the API endpoints related to user operations.
# It includes endpoints for getting user details and changing the user's password.

from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends,Path,APIRouter,HTTPException
from models import Todos,Users
from database import SessionLocal

from pydantic import BaseModel,Field
from starlette import status

from .auth import get_current_user
from passlib.context import CryptContext

# Create a FastAPI router for user endpoints with prefix '/user'
router = APIRouter(prefix='/user',
                   tags=['user'])

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic model to validate password change request
class UserVerification(BaseModel):
    password: str
    new_password:str = Field(min_length=6)

# Define dependencies for database session and current user
db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict,Depends(get_current_user)]

# Password hashing context using bcrypt
bcrypt_context = CryptContext(schemes=['bcrypt'],deprecated='auto')

# Endpoint to get the current user's details
@router.get('/',status_code=status.HTTP_200_OK)
async def get_user(user:user_dependency,db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401,detail='Authentication Failed')
    
    # Query the user by id
    return db.query(Users).filter(Users.id ==user['id']).first()

# Endpoint to change the current user's password
@router.put('/password',status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user:user_dependency,db:db_dependency,user_verification:UserVerification):
    if user is None:
        raise HTTPException(status_code=401,detail='Authentication Failed')

    # Query the user model by id
    user_model =db.query(Users).filter(Users.id ==user.get('id')).first()

    # Verify the current password matches the stored hashed password
    if not bcrypt_context.verify(user_verification.password,user_model.hashed_password):
        raise HTTPException(status_code=401,detail='Error on passowrd change')

    # Hash the new password and update the user model
    user_model.hashed_password = bcrypt_context.hash(user_verification.new_password)

    # Add and commit the updated user model to the database
    db.add(user_model)
    db.commit()



@router.put('/phonenumber/{phone_number}',status_code=status.HTTP_204_NO_CONTENT)
async def change_phone_number(user:user_dependency,db:db_dependency,phone_number:str):
    if user is None:
        raise HTTPException(status_code=401,detail='Authentication Failed')
    user_model = db.query(Users).filter(Users.id==user.get('id')).first()

    user_model.phone_number = phone_number

    db.add(user_model)
    db.commit()




 