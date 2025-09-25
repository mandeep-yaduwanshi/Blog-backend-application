from fastapi import FastAPI , Depends,APIRouter
from db import *
from sqlalchemy.orm import Session
from dtos import*
from authinticate import *
from controller import *
from helper import *


server = FastAPI()


BlogRouter = APIRouter(prefix="/blogs")

server.include_router(BlogRouter)
#LINK TO ACTUAL DATABASE
Base.metadata.create_all(engine)

@server.get("/")
def hello():
    return "Hii"


@server.post("/register")
def newUser(body:UserSchema,db:Session=Depends(get_db)):
    return register(body,db)

@server.post("/login")
def login_user(body:LoginSchema,db:Session=Depends(get_db)):
    return login(body, db)


@BlogRouter.get("/")
def seeblog(user:User=Depends(is_authinticated),db:Session=Depends(get_db)):
    return read_blog(user,db)

@BlogRouter.get("/all")
def seeAllblog(user:User,db:Session=Depends(get_db)):
    return getblogs(user,db)


@BlogRouter.post("/")
def add_blog(body:BlogSchema,db:Session=Depends(get_db)):
    return create_blog(body,db)

@BlogRouter.put("/")
def updateblog(body:BlogSchema,user:User=Depends(is_authinticated),db:Session=Depends(get_db)):
    return update_blog(body,db,user)

@BlogRouter.delete("/")
def deleteblog(user:User=Depends(is_authinticated),db:Session=Depends(get_db)):
    return delete_blog(db,user)