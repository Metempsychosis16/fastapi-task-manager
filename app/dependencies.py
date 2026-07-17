#!/usr/bin/python3

from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.token_service import verify_token
from app.models import UserDB

security=HTTPBearer()

def get_db():

    db = SessionLocal()
    
    try:
        yield db 

    finally:
        db.close()

async def get_current_user( 
                           credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials
    user_data = verify_token(token)
    
    return user_data

