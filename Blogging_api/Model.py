# 1. Create a complete Backend REST Apis with fastAPI for blogging api.
# 	a. user can create there account for blogging.
# 	b. after login user can write the blogs.
# 		1. blogs have title, content, and header_image. 
# 		2. Blogs can created by only authenticated user.
# 		3. user can update and delete only his/her blogs, not others.
# 		4. user can read any blogs, and see without login as well.


from sqlalchemy import Column, Integer, String, Text, ForeignKey
from db import Base
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable = True)
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    mobile = Column(Integer, nullable=True) 
    hass_password = Column(String)
    

class Blog(Base):
    __tablename__ = "blogs"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    header_image = Column(String, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
 

