<<<<<<< HEAD
from fastapi_mail import (FastMail, MessageSchema, ConnectionConfig)

from app.config import (MAIL_USERNAME, MAIL_PASSWORD, MAIL_SERVER, MAIL_PORT,MAIL_FROM)





async def send_verification_email(email:str,token:str):

    print( f"VERIFY EMAIL => {email}")

    print(f"TOKEN => {token}" )


async def send_password_reset_email(email:str,token:str):

    print(f"RESET EMAIL => {email}")

    print(f"TOKEN => {token}")


async def send_verification_email(email: str, token: str):
    message = MessageSchema(subject="Verify Email",recipients=[email],body=f"""Verification Token:{token} """, subtype="plain" )

    fm = FastMail(conf)

    await fm.send_message( message )


async def send_password_reset_email( email: str,token: str):

    message = MessageSchema(subject="Password Reset",recipients=[email],
        body=f"""
        Reset Token:

        {token}
        """,
        subtype="plain")
    fm = FastMail(conf)

    await fm.send_message(message)
=======
#!/usr/bin/python3

from fastapi_mail import FastMail,MessageSchema,ConnectionConfig

from app.config import MAIL_USERNAME,MAIL_PASSWORD,MAIL_FROM,MAIL_SERVER,MAIL_PORT,MAIL_STARTTLS,MAIL_SSL_TLS
>>>>>>> feature/email-verification


conf = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,
<<<<<<< HEAD
    MAIL_PORT=MAIL_PORT,
    MAIL_SERVER=MAIL_SERVER,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True
)
=======

    MAIL_PORT=MAIL_PORT,
    MAIL_SERVER=MAIL_SERVER,

    MAIL_STARTTLS=MAIL_STARTTLS,
    MAIL_SSL_TLS=MAIL_SSL_TLS,

    USE_CREDENTIALS=True
)
async def send_verification_email(email:str,token:str):

    verification_link=(f"http://localhost:5173/verify-email?token={token}")

    print(f"verfication email sent to {email}")

    print(verification_link)

    message = MessageSchema(
    subject="Verify Your Account",

    recipients=[email],

    body=f"""
    Click below to verify:
    {verification_link}

    """,

    subtype="plain"
    )

    fm = FastMail(conf)

    await fm.send_message(message)


async def send_password_reset_email(
        email:str,
        token:str
        ):

    reset_link=(
            f"http://localhost:5173/reset-password?token={token}"
            )

    message =MessageSchema(
            subject= "Reset Your Pasword",
            recipients=[email],
            body = f"""
            Click below to reset your password:

            {reset_link}

            """,

            subtype="plain"
            )
    fm = FastMail(conf)
    await fm.send_message(message)
>>>>>>> feature/email-verification
