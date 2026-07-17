#!/usr/bin/python3

import os 
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")
DATABASE_URL=os.getenv("DATABASE_URL")  
ACCESS_TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",60))
REFRESH_TOKEN_EXPIRE_DAYS=int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS",7))

if not SECRET_KEY:
    raise ValueError("SECRET_KEY missing")


MAIL_USERNAME = os.getenv("MAIL_USERNAME")

MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

MAIL_SERVER = os.getenv("MAIL_SERVER")

MAIL_PORT = int(os.getenv("MAIL_PORT",587 ))

MAIL_FROM = os.getenv( "MAIL_FROM")
MAIL_STARTTLS = os.getenv(
    "MAIL_STARTTLS",
    "True"
).lower() == "true"

MAIL_SSL_TLS = os.getenv(
    "MAIL_SSL_TLS",
    "False"
).lower() == "true"

REDIS_HOST=os.getenv("REDIS_HOST")
REDIS_PORT = os.getenv("REDIS_PORT")

LOGIN_RATE_LIMIT = os.getenv("LOGIN_RATE_LIMIT")
REGISTER_RATE_LIMIT = os.getenv("REGISTER_RATE_LIMIT")

LOGIN_LOCK_TIME = int(os.getenv("LOGIN_LOCK_TIME"))
MAX_LOGIN_ATTEMPTS = int(os.getenv("MAX_LOGIN_ATTEMPTS"))
