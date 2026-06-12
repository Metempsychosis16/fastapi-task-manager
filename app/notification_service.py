#!/usr/bin/python3

from uuid import uuid4

from app.models import NotificationDB

def create_notification(db,email:str,message:str):

    notification=NotificationDB(id=str(uuid4()),user_email=email,message=message)

    db.add(notification)
    db.commit()
    

    return notification
