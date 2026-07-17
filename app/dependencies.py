#!/usr/bin/python3

from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.models import UserDB

from app.database import SessionLocal
from app.auth import verify_token

security=HTTPBearer()

def get_db():

    db = SessionLocal()
    
    try:
        yield db 

    finally:
        db.close()

async def get_current_user( credentials: HTTPAuthorizationCredentials = Depends(security),db:Session=Depends(get_db)):

    token = credentials.credentials
    payload=verify_token(token)
    email = payload["email"]
    
    user = db.query(UserDB).filter(UserDB.email == email).first()


    if not user:
        raise HTTPException(status_code=404,detail="User not found" )

    return user
