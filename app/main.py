from fastapi import FastAPI
from . import models
from .database import engine
from .routers import (
    posts, 
    users,
    auth,
    votes
)

#models.Base.metadata.create_all(bind=engine) Create all tables by sqlalchemy
# after alembic its not userfull more

app = FastAPI()

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(votes.router)

@app.get("/")
def root():
    return {"message": "Welcome to my api"}
