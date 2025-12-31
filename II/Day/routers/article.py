from fastapi import APIRouter, Response, status,Depends
from typing import List
from schemas import ArticleBase,ArticleDisplay
from DB import db_article
from sqlalchemy.orm import Session
from DB.database import get_db
from auth.Oauth2 import get_current_user
from auth.Oauth2 import oauth2_scheme
from schemas import UserBase


router = APIRouter(prefix='/article', tags=['Article'])


# Create Article
@router.post('/',response_model=ArticleDisplay)
def create_article(request:ArticleBase,db:Session= Depends(get_db),current_user:UserBase = Depends(get_current_user)):
    return db_article.create_article(db,request)

# get specific Article
@router.get('/{id}')#,response_model=ArticleDisplay)
def get_article(id:int,db:Session= Depends(get_db),current_user:UserBase = Depends(get_current_user)):
    
    return {'data':db_article.get_article(db,id),
            'current_user':current_user}