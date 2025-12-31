# models.py - This file defines the database models for the application using SQLAlchemy ORM.

from database import Base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey

# Users model represents the users table in the database
class Users(Base):
    __tablename__ = 'users'

    # Unique identifier for each user (Primary Key)
    id = Column(Integer,primary_key=True)

    # User's email address, must be unique
    email =Column(String,unique=True)

    # Username chosen by the user, must be unique
    username =Column(String,unique=True)

    # User's first name
    first_name =Column(String)

    # User's last name
    last_name =Column(String)

    # Hashed password for authentication
    hashed_password =Column(String)

    # Boolean flag indicating if the user is active
    is_active =Column(Boolean,default=False)

    # Role of the user (e.g., admin, user)
    role =Column(String)

    phone_number = Column(String)

# Todos model represents the todos table in the database
class Todos(Base):
    __tablename__ = 'todos'
    
    # Unique identifier for each todo item (Primary Key)
    id = Column(Integer,primary_key=True,index=True)

    # Title of the todo item
    title =Column(String)

    # Description or details about the todo item
    description = Column(String)

    # Priority level of the todo item (e.g., 1-5)
    priority = Column(Integer)

    # Boolean flag indicating if the todo is complete
    complete = Column(Boolean,default=False)

    # Foreign key linking the todo to its owner (user)
    owner_id = Column(Integer,ForeignKey('users.id'))
