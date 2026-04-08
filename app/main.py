#uvicorn app.main:app --reload
from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post,user,auth,vote
from .config import settings


#command to create models, we dont need this after alembic setup
# models.Base.metadata.create_all(bind=engine)

#instace named as'app'
app=FastAPI()



app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/") 
def root():
   return {"message": "Hello World"}
 
