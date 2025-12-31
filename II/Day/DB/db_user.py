from sqlalchemy.orm.session import Session
from schemas import UserBase
from DB.models import DBUser
from DB.hash import Hash
from fastapi import status,HTTPException






# Write Data to SQL
def create_user(db:Session,request:UserBase):
    new_user = DBUser(username = request.username,
                      email = request.email,
                      password=Hash.bcrypt(request.password))
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# Read All users
def get_all_users(db:Session):
    return db.query(DBUser).all()

# Read one user
def get_user(db:Session,id:int):
    user = db.query(DBUser).filter(DBUser.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'User Not found {id}')
    return user


def get_user_by_username(db:Session,username:str):
    user = db.query(DBUser).filter(DBUser.username==username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Username Not found {username}')
    return user




# Update User
def update_user(db:Session,id:int,request:UserBase):
    user = db.query(DBUser).filter(DBUser.id == id)
    
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'User Not found {id}')
    
    user.update({
        DBUser.username:request.username,
        DBUser.email: request.email,
        DBUser.password: Hash.bcrypt(request.password)
    })
    db.commit()
    return 'Ok'

# Delete User
def delete_user(db:Session,id:int):
    user = db.query(DBUser).filter(DBUser.id ==id).first()
    
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'User Not found {id}')
    
    db.delete(user)
    db.commit()
    return 'ok delete'
