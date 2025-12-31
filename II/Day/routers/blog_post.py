from fastapi import APIRouter, Query, Body, Path
from pydantic import BaseModel
from typing import Optional, List, Dict

# Create a router for blog APIs
# All routes under this router will start with /blog
router = APIRouter(prefix='/blog', tags=['Blog'])


# Model to store image details related to a blog
class Image(BaseModel):
    url: str          # Image URL
    alias: str        # Alternate name for the image


# Main blog request model
class BlogModel(BaseModel):
    title: str                     # Blog title
    content: str                   # Blog content
    nb_comment: int                # Number of comments
    published: Optional[bool]      # Blog publish status
    tags: List[str] = []           # List of tags
    metadeta: Dict[str, str] = {   # Additional key-value info
        'key': 'val1'
    }
    image: Optional[Image] = None  # Optional image data


# Example API to create a blog (currently commented)
# @router.post('/new/{id}')
# def create_blog(blog: BlogModel, id: int, version: int = 1):
#     return {
#         'id': id,
#         'version': version,
#         'data': blog
#     }


# API to create a comment for a specific blog
@router.post("/new/{id}/comment/{comment_id}")
def create_comment(
    id: int,                       # Blog ID (path parameter)
    blog: BlogModel,               # Blog data (request body)

    # Optional query parameter for comment title
    comment_title: int = Query(
        None,
        title="CTitle of the comment",
        description="This is the description",
        alias='comment title',
        deprecated=True
    ),

    # Comment content received from request body
    # Must be lowercase letters and spaces only
    content: str = Body(
        ...,
        min_length=10,
        max_length=12,
        regex='^[a-z\s]*$'
    ),

    # Optional list query parameter for versioning
    v: Optional[List[str]] = Query(['1', '2', '3']),

    # Comment ID with validation rules
    # Must be greater than 5 and less than or equal to 10
    comment_id: int = Path(..., gt=5, le=10),
):
    
    # Return all received values as a response
    return {
        "body": blog,
        "id": id,
        "comment_id": comment_id,
        "comment_title": comment_title,
        "content": content,
        "Version": v
    }


def required_functionallity():
    return {'message':'learing fastapi is important'}