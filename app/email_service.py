#!/usr/bin/python3

async def send_verification_email(email:str,token:str):

    verification_link=(f"http://localhost:5173/verify-email?token={token}")

    print(f"verfication email sent to {email}")

    print(verification_link)



