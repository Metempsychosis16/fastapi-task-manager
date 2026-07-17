#!/usr/bin/python3


from pydantic import BaseModel,Field,EmailStr
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4
from sqlalchemy import Column,String,Boolean,ForeignKey,DateTime,text
from app.database import Base
from datetime import datetime

class TaskDB(Base):
    __tablename__="tasks"

    id=Column(String,primary_key=True,default=lambda:str(uuid4()))
    title=Column(String)
    description=Column(String)
    completed=Column(Boolean,default=False)
    owner_email=Column(String,ForeignKey("users.email"))
    created_at=Column(DateTime,default=datetime.utcnow,nullable=False)
    updated_at=Column(DateTime,default=datetime.utcnow,onupdate=datetime.utcnow,nullable=False)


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
    created_at:datetime
    updated_at:datetime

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
    role=Column(String,default="user")
    id=Column(String,primary_key=True,default=lambda:str(uuid4()))
    email=Column(String,unique=True)
    password=Column(String)
    is_verified=Column(Boolean,default=False,nullable=False,)



class SortOrder(str,Enum):
    asc="asc"
    desc="desc"
class MessageResponse(BaseModel):
    message:str


class RefreshTokenRequest(BaseModel):
    refresh_token:str
    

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
