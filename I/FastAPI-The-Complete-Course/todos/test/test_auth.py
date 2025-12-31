from .utills import *
from routers.auth import authenticate_user,get_db,create_access_token,ALGORITHM,SECRENT_KEY,get_current_user
from jose import jwt
from datetime import timedelta
import pytest
from fastapi import HTTPException


app.dependency_overrides[get_db] =override_get_db

def test_authenticate_user(test_user):
    db = TestingSessionLocal()

    authenticated_user = authenticate_user(test_user.username,'password',db)
    assert authenticated_user is not None
    assert authenticated_user.username == test_user.username

    non_existant_user = authenticate_user('worndcase','password',db)
    assert non_existant_user is False

    wrong_password_user = authenticate_user(test_user.username,'wrongpass',db)
    assert wrong_password_user is False


def test_create_access_token():
    username = 'testuer'
    user_id = 1
    role = 'user'
    expire_delta = timedelta(days=1)

    token = create_access_token(username,user_id,role,expire_delta)
    decoded_token = jwt.decode(token,SECRENT_KEY,algorithms=[ALGORITHM],options={'verify_signature':False})

    assert decoded_token['sub'] == username
    assert decoded_token['id'] == user_id
    assert decoded_token['role'] == role

@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    encode = {
        'sub':'testuer',
        'id':1,
        'role':'user',
    }
    token = jwt.encode(encode,SECRENT_KEY,algorithm=ALGORITHM)

    user = await get_current_user(token=token)
    assert user =={
        'username':'testuer',
        'id':1,
        'user_role':'user',
    }

@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    encode = {'role':'user'}
    token = jwt.encode(encode,SECRENT_KEY,algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as excinfo:
        await get_current_user(token=token)
    
    assert excinfo.value.status_code == 401
    assert excinfo.value.detail == 'Could not valid'




