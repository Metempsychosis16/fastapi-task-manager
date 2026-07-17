#!/usr/bin/python3

import os 
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")
DATABASE_URL=os.getenv("DATABASE_URL")  
ACCESS_TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",15))

REFRESH_TOKEN_EXPIRE_DAYS=int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS",7))

if not SECRET_KEY:
    raise ValueError("SECRET_KEY missing")

MAIL_USERNAME = os.getenv("MAIL_USERNAME")
MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
MAIL_FROM = os.getenv("MAIL_FROM")

MAIL_SERVER = os.getenv("MAIL_SERVER")
MAIL_PORT = int(os.getenv("MAIL_PORT",587))

MAIL_STARTTLS = os.getenv(
    "MAIL_STARTTLS"
) == "True"

MAIL_SSL_TLS = os.getenv(
    "MAIL_SSL_TLS"
) == "True"

<<<<<<< HEAD
MAIL_USERNAME = os.getenv("MAIL_USERNAME")

MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

MAIL_SERVER = os.getenv("MAIL_SERVER")

MAIL_PORT = int(os.getenv("MAIL_PORT",587 ))

MAIL_FROM = os.getenv( "MAIL_FROM")
=======

>>>>>>> feature/refresh-token

