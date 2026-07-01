from fastapi import FastAPI
from models import Base
from routers.users import router as users_router
from routers.posts import router as posts_router
from routers.comments import router as comments_router
from routers.tags import router as tags_router
from db import engine
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(_: FastAPI):
    print("The application is starting up.")
    Base.metadata.create_all(engine)
    yield
    print("The application is shutting down.")

app = FastAPI(title="Blog API", lifespan=lifespan)

app.include_router(users_router)
app.include_router(posts_router)
app.include_router(comments_router)
app.include_router(tags_router)


