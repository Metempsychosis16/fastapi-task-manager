#!/usr/bin/python3

from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta,UTC
from fastapi import HTTPException
from app.config import (SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES)



pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str):
    return pwd_context.hash(password)

# Verify password
def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


