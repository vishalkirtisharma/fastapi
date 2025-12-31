from fastapi import APIRouter
from fastapi.requests import Request
from custom_log import log
from fastapi import Depends
router = APIRouter(prefix='/dependencies',tags=['dependencies'],dependencies=[Depends(log)])

def convert_params(request:Request,seperator:str=''):
    query = []
    for key,value in request.query_params.items():
        query.append(f'{key} {seperator} {value}')    
    return query

def convert_headers(request:Request,seperator:str="--",query= Depends(convert_params)):
    out_headers = []
    for key,value in request.headers.items():
        out_headers.append(f'{key} {seperator} {value}')
    return {'headers':out_headers,'query':query}

@router.get('')
def get_items(seperator:str ='==',headers=Depends(convert_headers)):
    return {
        'items': ['a','b','c'],
        'headers':headers,
    }

@router.post('/new')
def create_item(headers=Depends(convert_headers)):
    return {
        'result':'new item created',
        'headers':headers

    }
class Accounts:

    def __init__(self,name:str,email:str):
        self.name = name
        self.email= email

@router.post('/user')
def create_user(name:str,email:str,password:str,account:Accounts=Depends()):
    return {
        'name':account.name,
        'email':account.email
    }