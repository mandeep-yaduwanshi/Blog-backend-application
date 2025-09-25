from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from Model import Blog, User
from dtos import *
from db import get_db
# from authinticate import get_current_user

# router = APIRouter(
#     prefix="/blogs",
#     tags=["Blogs"]
# )

def create_blog(body:BlogSchema, db: Session ):
    new_blog = Blog(**body.model_dump())
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog



def update_blog(user:User,body: BlogSchema, db: Session ):
    blog = db.query(Blog).filter(Blog.id == user.id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    
    data = body.model_dump()
    for k, v in data.items():
        setattr(blog, k, v)
    db.commit()
    db.refresh(blog)
    return {"Status": "Todo updated successfully", "UpdatedTodo": blog}
    


def delete_blog(user:User, db: Session):
    blog = db.query(Blog).filter(Blog.id == user.id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    db.delete(blog)
    db.commit()
    return {"detail": "Blog deleted successfully"}



def getblogs(db: Session):
    blogs = db.query(Blog).all()
    return blogs


def read_blog(user:User, db: Session):
    blog = db.query(Blog).filter(Blog.id == user.id).first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog












