from app.auth import create_access_token,verify_token
from jose import jwt,JWTError
from datetime import datetime,timedelta,UTC
from fastapi import HTTPException
from app.config import SECRET_KEY,ALGORITHM,REFRESH_TOKEN_EXPIRE_DAYS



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

def create_refresh_token(data:dict):

    to_encode=data.copy()
    expire=(datetime.now(UTC)+timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))

    to_encode.update({"exp":expire
                      ,"type":"refresh"
                      })
    
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

def verify_refresh_token(token:str):

    try:

        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

        if payload.get("type")!="refresh":

            raise HTTPException( status_code=401,detail="Invalid refresh token")

        return payload

    except JWTError:
        raise HTTPException( status_code=401, detail="Invalid refresh token")
