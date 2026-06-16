#!/usr/bin/python3


from pydantic import BaseModel,Field,EmailStr
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4
from sqlalchemy import Column,String,Boolean,ForeignKey,DateTime,text
from app.database import Base
<<<<<<< HEAD
from sqlalchemy import DateTime
from datetime import datetime

=======
from datetime import datetime
>>>>>>> feature/email-verification

class TaskDB(Base):
    __tablename__="tasks"

    id=Column(String,primary_key=True,default=lambda:str(uuid4()))
    title=Column(String)
    description=Column(String)
    completed=Column(Boolean,default=False)
    owner_email=Column(String,ForeignKey("users.email"))
<<<<<<< HEAD
    created_at = Column(DateTime,default=datetime.utcnow)
    updated_at = Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
=======
    created_at=Column(DateTime,default=datetime.utcnow,nullable=False)
    updated_at=Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow,nullable=False)

>>>>>>> feature/email-verification

class TaskCreate(BaseModel):

    title:str=Field(min_length=3,max_length=70)
    description:Optional[str]=Field(min_length=5,max_length=1000)
    completed:Optional[bool]=False

class TaskUpdate(BaseModel):

    title: Optional[str]=None
    description :Optional [str]=None
    completed:Optional[bool]=None

class TaskResponse(BaseModel):

    id:UUID
    title:str
    description:str
    completed:bool
<<<<<<< HEAD
    created_at: datetime
    updated_at: datetime
    model_config={
        "from_attributes":True}
=======
    created_at:datetime
    updated_at:datetime

>>>>>>> feature/email-verification
class UserCreate(BaseModel):
    email:EmailStr
    password:str

    model_config={  
                  "json_schema_extra": {
                      "example":{
                      "email":"test@gmail.com",
                      "password":"123456"
                      } 
                 }
            }


            

class UserResponse(BaseModel):
    id:str
    email:EmailStr

class UserDB(Base):
    __tablename__="users"
<<<<<<< HEAD

=======
    role=Column(String,default="user")
>>>>>>> feature/refresh-token
    id=Column(String,primary_key=True,default=lambda:str(uuid4()))
    email=Column(String,unique=True)
    password=Column(String)
<<<<<<< HEAD
    is_verified = Column(Boolean,default=False,nullable=False)
=======
    is_verified=Column(Boolean,default=False,nullable=False,)


>>>>>>> feature/email-verification

class SortOrder(str,Enum):
    asc="asc"
    desc="desc"
class MessageResponse(BaseModel):
    message:str


<<<<<<< HEAD
class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token:str
    new_password:str=Field(min_length=6)
=======
class RefreshTokenRequest(BaseModel):
    refresh_token:str
<<<<<<< HEAD
>>>>>>> feature/refresh-token
=======
    

class ForgotPasswordRequest(BaseModel):
    email:str

class ResetPasswordRequest(BaseModel):
    token:str
    new_password:str


class NotificationDB(Base):
    __tablename__="notifications"

    id=Column(String,primary_key=True)

    user_email=Column(String,nullable=False)

    message=Column(String,nullable=False)

    is_read=Column(Boolean,default=False)

    created_at=Column(DateTime,default=datetime.utcnow)
>>>>>>> feature/email-verification
