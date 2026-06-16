<<<<<<< HEAD
from app.auth import create_access_token,verify_token



def create_verification_token(email:str):

    return create_access_token(
        {
            "sub": email,
            "type": "verify"
        }
    )


def create_reset_token(email:str):

    return create_access_token(
        {
            "sub": email,
            "type": "reset"
        }
    )
=======
#!/usr/bin/python3
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta,UTC
from fastapi import HTTPException
from app.config import (SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES,REFRESH_TOKEN_EXPIRE_DAYS)





def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.now(UTC) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def create_refresh_token(data:dict):

    to_encode=data.copy()
    expire= datetime.now(UTC) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)

    to_encode.update({"exp":expire,

                      "type":"refresh"})

    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return token




def verify_token(token: str):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")
        role=payload.get("role")

        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        if role is None:
            raise HTTPException(
                    status_code=401,
                    detail="Role missing in toke"
    
                    )

        return {"email":email,"role":role}

    except JWTError as e:

        print(e)

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )



def verify_refresh_token(token:str):

    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)

        token_type=payload.get("type")

        if token_type!= "refresh":


            raise HTTPException(status_code=401,detail="Invalid refresh token")
        
        return payload


    except  JWTError as e:
        print(e)

        raise HTTPException(status_code=404,detail="Invalid refresh token")


>>>>>>> feature/refresh-token
