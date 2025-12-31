from fastapi import APIRouter, Response, status,Depends
from typing import Optional
from routers.blog_post import required_functionallity
# Create a router for blog-related APIs
# All routes will start with /blog
router = APIRouter(prefix='/blog', tags=['Blog'])



# API to get a specific comment of a blog
# Path parameters:
# - id: blog ID
# - comment_id: comment ID
# Query parameters:
# - valid: boolean flag
# - username: optional username
@router.get('/blog/{id}/comments/{comment_id}', tags=['comment'])
def get_comment(
    id: int,
    comment_id: int,
    valid: bool,
    username: Optional[str] = None
):
    # Return all received values as a response
    return {
        'message': f"{id} {comment_id} {valid} {username}"
    }


# API to get a blog by its ID
# Returns 200 if blog is found
# Returns 404 if blog ID is greater than 5
@router.get(
    '/blog/{id}',
    status_code=status.HTTP_200_OK,
    summary='get blog',
    description='get all the data related to the blog',
    response_description='Details of the requested blog'
)
def get_blog(id: int, response: Response,req_param:dict=Depends(required_functionallity)):
    
    # If blog ID is greater than 5, treat it as not found
    if id > 5:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {'error': f'{id} not found','req':req_param}
    
    # If blog ID is valid, return success response
    response.status_code = status.HTTP_200_OK
    return {'message': 'Hello','req':req_param}
