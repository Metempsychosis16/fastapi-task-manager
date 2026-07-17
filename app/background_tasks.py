#!/usr/bin/python3

from app.email_service import send_verification_email

async def send_welcome_email_task(email:str,verification_link:str):

    await send_verification_email(
    email=email,token=verification_link)
