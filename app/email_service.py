#!/usr/bin/python3

from fastapi_mail import FastMail,MessageSchema,ConnectionConfig

from app.config import MAIL_USERNAME,MAIL_PASSWORD,MAIL_FROM,MAIL_SERVER,MAIL_PORT,MAIL_STARTTLS,MAIL_SSL_TLS


conf = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,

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
