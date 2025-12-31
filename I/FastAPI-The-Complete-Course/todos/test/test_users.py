from .utills import *
from routers.users import get_db,get_current_user
from fastapi import status


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get('/user')
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] =='testuser'
    assert response.json()['email'] =='testuser@example.com'
    assert response.json()['role'] =='admin'
    assert response.json()['first_name'] =='test'
    assert response.json()['last_name'] =='test'

def test_change_password_success(test_user):
    response = client.put('user/password',json={
        'password':'password',
        'new_password':'newpassword',
    })
    assert response.status_code == status.HTTP_204_NO_CONTENT



def test_change_password_invalid_password(test_user):
    response = client.get('/user')
    response = client.put('user/password',json={
        'password':'password1',
        'new_password':'newpassword',
    })
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail':'Error on passowrd change'}


def test_phone_change_success(test_user):
    response = client.put('user/phonenumber/1234567890')
    assert response.status_code == status.HTTP_204_NO_CONTENT