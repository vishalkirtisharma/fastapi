from fastapi import FastAPI
from DB import models
from DB.database import engine
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
#############################
######## Add Router #########
#############################
from routers import blog_get,blog_post,\
                    user,article,product,\
                    file,templates,depenendency
from auth import authentication


app =  FastAPI()
for route in [article,blog_get,blog_post,user,\
              product,authentication,file,templates,depenendency]:

    app.include_router(route.router)



from exceptions import StoryException
from fastapi import Request
from fastapi.responses import JSONResponse,PlainTextResponse

@app.exception_handler(StoryException)
def story_exception_handler(request:Request,exc:StoryException):
    return JSONResponse(status_code=418,content={'detail':exc.name})

@app.exception_handler(HTTPException)
def custom_handler(request:Request,exc:StoryException):
    return PlainTextResponse(str(exc),status_code=400)

models.Base.metadata.create_all(engine)
origins = []
app.add_middleware(CORSMiddleware,
                   allow_origins =origins,
                   allow_credentials=True,
                   allow_methods = ['*'],
                   allow_headers = ['*']
                     )

app.mount('/files',StaticFiles(directory='files'),name='files')
app.mount('/templates/static',StaticFiles(directory='templates/static'),name='static')

import time

@app.middleware('http')
async def add_middleware(request:Request,call_next):
    start_time = time.perf_counter()
    
    response = await call_next(request)
    duration = time.perf_counter()- start_time
    response.headers['duration'] = str(duration)
    return response

from fastapi.responses import HTMLResponse
from client import html
from fastapi.websockets import WebSocket
@app.get('/')
async def get():
    return HTMLResponse(html)

clients = []

@app.websocket('/chat')
async def websocket_endpoint(websocket:WebSocket):
    await websocket.accept()
    clients.append(websocket)
    while True:
        data = await websocket.receive_text()
        for client in clients:
            await client.send_text(data)
