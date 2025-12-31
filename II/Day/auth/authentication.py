from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm.session import Session
from DB.database import get_db
from DB import models
from DB.hash import Hash 
from auth import Oauth2
router = APIRouter(prefix='',tags=['authentication'])

@router.post('/token')
def get_token(request:OAuth2PasswordRequestForm = Depends(),db:Session = Depends(get_db)):
    user = db.query(models.DBUser).filter(models.DBUser.username ==request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='user not found')
    
    if not Hash.verify(user.password,request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Password not match')

    access_token = Oauth2.create_access_token(data={'sub':user.username})
    return {'access_token':access_token,
            'token_type':'bearer',
            'user_id':user.id,
            'username':user.username
            }     



    
