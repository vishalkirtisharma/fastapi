from pydantic import BaseModel
from typing import List

# Article Inside User Display
class Article(BaseModel):
    title:str
    content: str
    published: bool

    class Config():
        from_attributes = True



class UserBase(BaseModel):
    username : str
    email: str
    password: str


class UserDisplay(BaseModel):
    username:str
    email:str
    items : List[Article] = []

    class Config():
        from_attributes  =True



# User Inside Article Display
class User(BaseModel):
    id :int
    username: str
    class Config():
        from_attributes  =True


class ArticleBase(BaseModel):
    title: str
    content: str
    published: bool
    creator_id : int

class ArticleDisplay(BaseModel):
    title: str
    content: str
    published: bool
    user: User

    class Config():
        from_attributes  =True

class ProductsBase(BaseModel):
    title:str
    description: str
    price: float