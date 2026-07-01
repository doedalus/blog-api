from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from models import Tag
from mappers import tag_to_scheme
from schemes import TagCreateScheme, TagScheme

router = APIRouter(
    prefix="/tags",
    tags=["tags"],
)

@router.post("/", response_model=TagScheme, summary="Create a new tag")
def create_tag(tag: TagCreateScheme, db: Session = Depends(get_db)):
    new_tag = Tag(name=tag.name)
    db.add(new_tag)
    db.commit()
    db.refresh(new_tag)
    return tag_to_scheme(new_tag)

@router.get("/", response_model=list[TagScheme], summary="Get all tags")
def get_tags(db: Session = Depends(get_db)):
    tags = db.query(Tag).all()
    return [tag_to_scheme(tag) for tag in tags]