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
