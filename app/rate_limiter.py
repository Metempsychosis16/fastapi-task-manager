#!/usr/bin/python3

from fastapi import HTTPException 

from app.config import ( MAX_LOGIN_ATTEMPTS,
                        LOGIN_LOCK_TIME)

from app.redis_client import redis_client


def check_login_limit(ip:str):
    key = f"login_attempts: {ip}"

    attempts = redis_client.get(key)

    if attempts and int(attempts) >=MAX_LOGIN_ATTEMPTS:
        
        raise HTTPException(status_code=429,
                            detail="Too many login attemps. Try again later.")


def failed_login(ip:str):

    key=f"login_attempts: {ip}"
    if redis_client.exists(key):
        redis_client.incr(key)
        
    else:
        redis_client.set(key,1,ex=LOGIN_LOCK_TIME
                         )


def successful_login(ip:str):
    redis_client.delete(f"login attempts: {ip}"
                        )


