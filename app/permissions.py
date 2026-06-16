#!/usr/bin/python3

from fastapi import Depends
from fastapi import HTTPException

from app.dependencies import ( get_current_user)


def require_admin(current_user=Depends(get_current_user)):

    if current_user.role != "admin":

        raise HTTPException(status_code=403,detail="Admins only")

    return current_user
