# main.py - This is the main entry point of the FastAPI application.
# It sets up the FastAPI app, initializes the database tables, and includes API routers.

from fastapi import FastAPI,Request
from models import Base 
from database import engine
from routers import auth,todo,admin,users

# from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles


from fastapi import status
from fastapi.responses import RedirectResponse
# Create an instance of the FastAPI application
app = FastAPI()

# Create all database tables based on the models defined in models.py
Base.metadata.create_all(bind=engine)



app.mount('/static',StaticFiles(directory='static'),name='static')

@app.get('/healthy')
def health_check():
    return {'status':'Healthy'}


@app.get('/')
def test(request:Request):
    return RedirectResponse(url='/todos/todo-page',status_code=status.HTTP_302_FOUND)

# Include the authentication router to handle user authentication endpoints
app.include_router(auth.router)

# Include the todo router to handle todo-related endpoints
app.include_router(todo.router)

# Include the admin router to handle admin-specific endpoints
app.include_router(admin.router)

# Include the users router to handle user-related endpoints
app.include_router(users.router)

