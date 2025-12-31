from fastapi import FastAPI

from enum import Enum
from typing import Optional

app = FastAPI()

@app.get('/')
def index():
    return 'hello world'

# @app.get('blog/all')
# def get_all():
#     return f'all provided'

@app.get('/blog/all')
def get_all(page=1,page_size:Optional[int]= None):
    return {'message': f' all{ page_size} of {page}'}


@app.get('/blog/{id}/comments/{comments_id}')
def get_comment(id:int,comments_id:int,valid:bool=True,username:Optional[str]=None):
    return {'message': f'{id} {comments_id}' }

# Define Enum properly
class BlogType(str, Enum):
    short = "short"
    story = "story"
    howto = "howto"

# Fix path and f-string
@app.get("/blog/type/{type}")
def get_blog_type(type: BlogType):
    return {"message": f"blogtype {type}"}



@app.get('/{id}')
def get_blog(id:int):
    return f'hello {id}'
