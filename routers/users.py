from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from models import User
from mappers import user_to_scheme
from schemes import UserCreateScheme, UserUpdateScheme, UserScheme

router = APIRouter(
    tags=["users"],
    prefix="/users",
)

@router.get("/", response_model=list[UserScheme], summary="Get all users")
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [user_to_scheme(user) for user in users]

@router.get("/{user_id}", response_model=UserScheme, summary="Get user")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user_to_scheme(user)

@router.post("/", response_model=UserScheme, summary="Create new user")
def create_user(user: UserCreateScheme, db: Session = Depends(get_db)):
    db_user = User(username=user.username)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return user_to_scheme(db_user)

@router.put("/{user_id}", response_model=UserScheme, summary="Update user")
def update_user(user_id: int, user: UserUpdateScheme, db: Session = Depends(get_db)):
    user_query = db.query(User).filter(User.id == user_id).one_or_none()
    if user_query is None:
        raise HTTPException(status_code=404, detail="User not found")
    user_query.username = user.username
    db.commit()
    db.refresh(user_query)
    return user_to_scheme(user_query)

@router.delete("/{user_id}", summary="Delete user")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_query = db.query(User).filter(User.id == user_id).one_or_none()
    if user_query is None:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user_query)
    db.commit()
    return {"message": "User deleted"}