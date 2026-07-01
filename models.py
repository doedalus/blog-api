from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, relationship
from sqlalchemy.orm import mapped_column
from typing import List

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]
    posts: Mapped[List["Post"]] = relationship(back_populates="user", lazy="selectin", cascade="all, delete-orphan")
    comments: Mapped[List["Comment"]] = relationship(back_populates="user", lazy="selectin", cascade="all, delete-orphan")


class Post(Base):
    __tablename__ = 'posts'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    content: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete="CASCADE"))
    user: Mapped[User] = relationship(back_populates="posts", lazy="joined")
    comments: Mapped[List["Comment"]] = relationship(back_populates="post", lazy="selectin", cascade="all, delete-orphan")
    tags: Mapped[List["Tag"]] = relationship(back_populates="posts", lazy="selectin", secondary="posts_tags")


class Comment(Base):
    __tablename__ = 'comments'

    id: Mapped[int] = mapped_column(primary_key=True)
    content: Mapped[str]
    post_id: Mapped[int] = mapped_column(ForeignKey('posts.id', ondelete="CASCADE"))
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete="CASCADE"))
    user: Mapped["User"] = relationship(back_populates="comments", lazy="joined")
    post: Mapped["Post"] = relationship(back_populates="comments", lazy="joined")


class Tag(Base):
    __tablename__ = 'tags'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    posts: Mapped[List["Post"]] = relationship(back_populates="tags", lazy="selectin", secondary="posts_tags")


class PostTag(Base):
    __tablename__ = 'posts_tags'

    post_id: Mapped[int] = mapped_column(ForeignKey('posts.id'), primary_key=True)
    tag_id: Mapped[int] = mapped_column(ForeignKey('tags.id'), primary_key=True)