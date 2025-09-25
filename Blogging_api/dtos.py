from pydantic import BaseModel
from typing import Literal
from datetime import date

class UserSchema(BaseModel):
    name: str 
    email:str
    username :str
    mobile:str 
    password:str

class BlogSchema(BaseModel):
    __tablename__ = "blogs"
    
    id = int
    title = str
    content = str
    header_image = str
    owner_id = str
 
class LoginSchema(BaseModel):
    username:str
    password:str


