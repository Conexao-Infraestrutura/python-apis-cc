from pydantic import BaseModel, EmailStr
from pydantic.types import conint
from typing import Optional, Annotated, Union
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserOut
    class Config:
        from_attributes = True

class PostOut(BaseModel):
    Post: Post
    votes: int
    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[Union[str, int]] #FIXME

class Vote(BaseModel):
    post_id: int
    dir: Annotated[int, conint(le=1)]