# routers/auth.py - This file defines the API endpoints related to authentication.
# It includes user creation, login, JWT token creation and verification.

from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel
from models import Users
from passlib.context import CryptContext

from database import SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from starlette import status
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer

from jose import jwt,JWTError
from datetime import timedelta
from datetime import datetime,timezone


from fastapi import Request
from fastapi.templating import Jinja2Templates

# Create a FastAPI router for authentication endpoints with prefix '/auth'
router = APIRouter(prefix='/auth',
                   tags=['Authentication'])

# Secret key and algorithm for JWT token encoding and decoding
SECRENT_KEY = '9e47b0a5f01d3c81e5f4c8f758e3b79c92f79a9d418f61db1b2904d413fc0b7e'
ALGORITHM = "HS256"

# Password hashing context using bcrypt
bcrypt_context = CryptContext(schemes=['bcrypt'],deprecated='auto')

# OAuth2 scheme for bearer token authentication
oauth2_barer = OAuth2PasswordBearer(tokenUrl='auth/token')

# Pydantic model for user creation request validation
class CreateUserRequest(BaseModel):
    username:str
    email:str
    first_name:str
    last_name:str
    password:str
    role:str
    phone_number : str


# Pydantic model for token response
class Token(BaseModel):
    access_token: str
    token_type: str

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Define dependency for database session
db_dependency = Annotated[Session,Depends(get_db)]


templates = Jinja2Templates(directory='templates')

## Pages ##
@router.get('/login-page')
def render_login(request:Request):
    return templates.TemplateResponse('login.html',{'request':request})


@router.get('/register-page')
def render_login(request:Request):
    return templates.TemplateResponse('register.html',{'request':request})





### Endpoints ###
# Function to authenticate user credentials
def authenticate_user(username:str,password:str,db):
    user=db.query(Users).filter(Users.username==username).first()
    if not user:
        return False

    if not bcrypt_context.verify(password,user.hashed_password):
        return False
    
    return user

# Function to create a JWT access token for a user
def create_access_token(username:str,user_id:int,role:str,expire_delta:timedelta):
    encode={'sub':username,'id':user_id,"role":role}
    expires= datetime.now(timezone.utc) + expire_delta
    encode.update({'exp':expires})

    return jwt.encode(encode,SECRENT_KEY,algorithm=ALGORITHM)

# Dependency to get the current user from the JWT token
async def get_current_user(token:Annotated[str,Depends(oauth2_barer)]):
    try:
        payload = jwt.decode(token,SECRENT_KEY,algorithms=[ALGORITHM])
        username:str = payload.get('sub')
        user_id:int =payload.get('id')
        user_role:str =payload.get('role')
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='Could not valid')
        
        return {'username':username,'id':user_id,'user_role':user_role}
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='Could not valid')

# Endpoint to create a new user
@router.post('/',status_code=status.HTTP_201_CREATED)
async def create_user(db:db_dependency,
                      create_user_request:CreateUserRequest):
    create_user_model = Users(
        email = create_user_request.email,
        username = create_user_request.username,
        first_name = create_user_request.first_name,
        last_name = create_user_request.last_name,
        hashed_password = bcrypt_context.hash(create_user_request.password),
        role = create_user_request.role,
        is_active=True,
        phone_number = create_user_request.phone_number
    )

    db.add(create_user_model)
    db.commit()

# Endpoint to login and get an access token
@router.post('/token',response_model=Token)
async def login_for_access_token(form_data:Annotated[OAuth2PasswordRequestForm,Depends()],db:db_dependency):
    user =authenticate_user(form_data.username,form_data.password,db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail='Could not valid')

    # vishal.sharma
    # Test@1234
    token = create_access_token(user.username,user.id,user.role,timedelta(minutes=20))

    return {'access_token':token,'token_type':'bearer'}



