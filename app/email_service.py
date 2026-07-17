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


conf = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,
    MAIL_PORT=MAIL_PORT,
    MAIL_SERVER=MAIL_SERVER,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True
)
