# database.py - This file sets up the database connection and session management using SQLAlchemy.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

# Define the database URL for SQLite database file
SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:Crystal%4011@localhost/ToDoApplicationDatabase'

# Create the SQLAlchemy engine to connect to the SQLite database
# The 'check_same_thread' argument is set to False to allow usage with multiple threads
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'
# engine = create_engine(SQLALCHEMY_DATABASE_URL,connect_args={'check_same_thread':False}) #SQL Lite only

# Create a configured "Session" class for database sessions
SessionLocal= sessionmaker(autocommit=False,autoflush=False,bind=engine)

# Base class for all database models to inherit from
Base = declarative_base()

