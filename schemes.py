from pydantic import BaseModel
from typing import List


class UserScheme(BaseModel):
    id: int
    username: str


class UserCreateScheme(BaseModel):
    username: str


class UserUpdateScheme(BaseModel):
    username: str


class CommentScheme(BaseModel):
    id: int
    content: str
    post_id: int
    user_id: int


class CommentCreateScheme(BaseModel):
    content: str
    post_id: int
    user_id: int


class TagScheme(BaseModel):
    id: int
    name: str


class TagCreateScheme(BaseModel):
    name: str


class PostScheme(BaseModel):
    id: int
    title: str
    content: str
    user_id: int
    comments: List[CommentScheme]
    tags: List[TagScheme]

class PostCreateScheme(BaseModel):
    title: str
    content: str
    user_id: int