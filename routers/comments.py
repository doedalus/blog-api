from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models import Comment
from mappers import comment_to_scheme
from schemes import CommentCreateScheme, CommentScheme

router = APIRouter(
    tags=["comments"],
    prefix="/comments",
)

@router.post("/", response_model=CommentScheme, summary="Create a new comment")
def create_comment(comment: CommentCreateScheme, db: Session = Depends(get_db)):
    new_comment = Comment(content=comment.content, post_id=comment.post_id ,user_id=comment.user_id)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return comment_to_scheme(new_comment)

@router.delete("/{comment_id}", summary="Delete a comment")
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    comment = db.query(Comment).filter(Comment.id == comment_id).one_or_none()
    if comment is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    db.delete(comment)
    db.commit()
    return {"message": "Comment deleted"}