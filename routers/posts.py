from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models import Post, Tag
from mappers import post_to_scheme, tag_to_scheme, comment_to_scheme
from schemes import PostCreateScheme, PostScheme, CommentScheme, TagScheme

router = APIRouter(
    tags=["posts"],
    prefix="/posts",
)

@router.get("/", response_model=list[PostScheme], summary="Get all posts")
def get_posts(db: Session = Depends(get_db)):
    posts = db.query(Post).all()
    return [post_to_scheme(post) for post in posts]

@router.post("/", response_model=PostScheme, summary="Create a new post")
def create_post(post: PostCreateScheme, db: Session = Depends(get_db)):
    db_post = Post(title=post.title, content=post.content, user_id=post.user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return post_to_scheme(db_post)

@router.get("/{post_id}", response_model=PostScheme, summary="Get a post")
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).one_or_none()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return post_to_scheme(post)

@router.delete("/{post_id}", summary="Delete a post")
def delete_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).one_or_none()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(post)
    db.commit()
    return {"message": "Post deleted"}

@router.get("/{post_id}/comments", response_model=list[CommentScheme], summary="Get all comments for a post")
def get_post_comments(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).one_or_none()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return [comment_to_scheme(comment) for comment in post.comments]

@router.post("/{post_id}/tags/{tag_id}", response_model=PostScheme, summary="Add tag to post")
def add_tag_to_post(post_id: int, tag_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).one_or_none()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    tag = db.query(Tag).filter(Tag.id == tag_id).one_or_none()
    if tag is None:
        raise HTTPException(status_code=404, detail="Tag not found")
    post.tags.append(tag)
    db.commit()
    db.refresh(post)
    return post_to_scheme(post)

@router.get("/{post_id}/tags", response_model=list[TagScheme], summary="Get all tags for a post")
def get_tags_for_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).one_or_none()
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return [tag_to_scheme(tag) for tag in post.tags]