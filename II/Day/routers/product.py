from fastapi import APIRouter, Response, status,Depends,Header,Cookie,Form
from typing import List,Optional
from schemas import ArticleBase,ArticleDisplay
from DB import db_article
from sqlalchemy.orm import Session
from DB.database import get_db
from fastapi.responses import HTMLResponse,PlainTextResponse
from custom_log import log

router = APIRouter(prefix='/product', tags=['Product'])

products = ['watch','camera','phone']

import time
import asyncio


async def time_consuming_funcitionally():
    await asyncio.sleep(5)
    print( 'ok')

@router.post('/new')
def create_product(name:str = Form(...)):
    products.append(name)
    return products


@router.get('/all')
async def get_all_product():
    log('myapi','get all product')
    print('start')
    await time_consuming_funcitionally()
    print('after')
    data = ' '.join(products)
    response  = Response(status_code=status.HTTP_404_NOT_FOUND,content=data,media_type='text/plain')
    response.set_cookie(key='test_key',value='test_value')
    return response

@router.get('/{id}',responses={
    200:{'content':{'text/html':{"example":"<div>Product</div>"}},'description':'Return the HTML for object'},
    400:{'content':{'text/plain':{"example":"product not found"}},'description':'A error message'},

})

@router.get('/withheader')
def get_products(response:Response, \
                 custom_header:Optional[List[str]]= Header(None),
                test_key: Optional[str] = Cookie(None)):
    if custom_header:
        response.headers['custom_response_header'] = ', '.join(custom_header)
    return {
        'data':products,
        'custom_header': custom_header,
        'my_cookie': test_key
        }



def get_product(id:int):
    if id > len(products):
        out = 'Product not avaliable'
        return PlainTextResponse(content=out,media_type='text/plain')
    else:
        product = products[id]
        out = f'''
            <head>
            <style>
            .product{{
                width:500px;
                height: 30px;
                border: 2px inset green;
                }}
                </style>
                </head>
                <div class="product"> {product} </div>

            '''
        return HTMLResponse(content= out,media_type='text/html')
    

