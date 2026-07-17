#!/usr/bin/python3


from fastapi import APIRouter,Depends,HTTPException,status,Request
from sqlalchemy.orm import Session
from app.database import SessionLocal
from uuid import uuid4
from sqlalchemy import desc


from app.models import TaskDB,TaskCreate,TaskUpdate,TaskResponse,UserCreate,UserResponse,UserDB,SortOrder,MessageResponse
from app.auth import hash_password,verify_password,create_access_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth import verify_token
from app.dependencies import get_db,get_current_user
from fastapi import UploadFile,File
import shutil
import os
from app.redis_client import redis_client
from app.cache_service import get_cache,set_cache
from app.models import ForgotPasswordRequest,ResetPasswordRequest,RefreshTokenRequest
from app.token_service import create_verification_token,create_reset_token,create_refresh_token,verify_refresh_token
from app.email_service import send_verification_email,send_password_reset_email
from app.permissions import require_admin

from app.rate_limiter import check_login_limit,failed_login,successful_login

router=APIRouter()





@router.get("/protected")
async def protected_route(current_user:str = Depends(get_current_user)):
    return{
            "message":"Protected route accessed",
            "user":current_user

            }


@router.post("/tasks",response_model=TaskResponse)
async def create_task(task:TaskCreate,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):

    db_task=TaskDB(title=task.title,description=task.description,completed=task.completed,owner_email=current_user.email)

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    cache_pattern = f"tasks:{current_user.email}:*"

    for key in redis_client.scan_iter(cache_pattern):

        redis_client.delete(key)

    return db_task



@router.get("/tasks",tags=["Tasks"],response_model=list[TaskResponse])
async def get_taskdb(skip:int=0,limit:int=10,q:str|None=None,completed:bool|None=None,sort:SortOrder=SortOrder.asc ,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):

   
    cache_key=(f"tasks:{current_user.email}:"
               f"{skip}:{limit}:{q}:{completed}:{sort}")

    cached_tasks= get_cache(cache_key)
    if cached_tasks:
        return cached_tasks


    query=db.query(TaskDB).filter(TaskDB.owner_email==current_user.email)


    

    if q:
        query=query.filter(TaskDB.title.contains(q))

    if completed is not None:
        query=query.filter(TaskDB.completed==completed)

    if sort==SortOrder.desc:
        query=query.order_by(desc(TaskDB.title))
    else:
        query=query.order_by(TaskDB.title)

    tasks=query.offset(skip).limit(limit).all()


    task_data = [
        {
            "id": str(task.id),
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }
        for task in tasks]

    set_cache(
        cache_key,
        task_data
    )
        
    return task_data

@router.get("/tasks/{task_id}",response_model=TaskResponse)

async def get_task(task_id:str,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):
    task=db.query(TaskDB).filter(TaskDB.id==task_id,TaskDB.owner_email==current_user.email).first()
   
    if not task:
        raise HTTPException(status_code=404,detail="task not found")

    return task
   



@router.put("/tasks/{task_id}",response_model=TaskResponse)
async def update_task(task_id:str,updated:TaskUpdate,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):
    task= db.query(TaskDB).filter(TaskDB.id==task_id,TaskDB.owner_email==current_user.email).first()

    if not task:
        raise HTTPException(status_code=404,detail="Task not found")

    

    if updated.title is not None:
        task.title=updated.title
    if updated.description is not None:
        task.description=updated.description
    if updated.title is not None:
        task.completed=updated.completed
    db.commit()
    db.refresh(task)

    cache_pattern = f"tasks:{current_user.email}:*"

    for key in redis_client.scan_iter(cache_pattern):

        redis_client.delete(key)

    return task
    

@router.delete("/tasks/{task_id}",response_model=MessageResponse,tags=["Delete Task"],summary="Delete a user",description="Delete a user with id",status_code=status.HTTP_200_OK)

async def delete_task(task_id:str,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):

    task=db.query(TaskDB).filter(TaskDB.id==task_id,TaskDB.owner_email==current_user.email).first()
    
    if not task:
        raise HTTPException(status_code=404,detail="task not found")

    db.delete(task)
    db.commit()

    cache_pattern = f"tasks:{current_user.email}:*"

    for key in redis_client.scan_iter(cache_pattern):
        redis_client.delete(key) 

    return MessageResponse(message="Task Deleted")


@router.post("/register",tags=["Authentication"],summary="Register a new user",description="Creates a new account with hased password",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
async def register(user:UserCreate,db:Session=Depends(get_db)):
    
    existing_user= db.query(UserDB).filter(UserDB.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already exists")

    db_user=UserDB(email=user.email,password=hash_password(user.password),is_verified=False)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    token = create_verification_token(db_user.email)
    await send_verification_email(db_user.email,token)
    return db_user

@router.post("/verify-email")
async def verify_email(token:str,db:Session=Depends(get_db)):

    email=verify_token(token)
    user=(db.query(UserDB).filter(UserDB.email == email).first())

    if not user:
        raise HTTPException( status_code=404, detail="User not found")

    user.is_verified=True

    db.commit()

    return { "message": "Email verified"}






@router.post("/login",tags=["Login"],summary="User Login",status_code=status.HTTP_200_OK)

async def login(user:UserCreate,request:Request,db:Session=Depends(get_db)):
    ip=request.client.host
    check_login_limit(ip)
    db_user=db.query(UserDB).filter(UserDB.email==user.email).first()

    if not db_user:
        failed_login(ip)

        raise HTTPException( status_code=401,detail="Invalid Credentials" )


    if not db_user.is_verified:


        raise HTTPException(status_code=403,detail="Verify your email first")
    if not verify_password(user.password,db_user.password):

        failed_login(ip)
        raise HTTPException(status_code=401,detail="Invalid Credentials")

    succuessful_login(iip)

    access_token=create_access_token({"sub":db_user.email ,"role":db_user.role})
    refresh_token=create_refresh_token({"sub":db_user.email,"role":db_user.role})

    return {"access_token":access_token,
            "refresh_token":refresh_token
            }

@router.post("/refresh")
async def refresh_token_route(data:RefreshTokenRequest):

    payload=verify_refresh_token(data.refresh_token)

    access_token=create_access_token({"sub":payload["sub"], "role":payload["role"]})

    return{"access_token":access_token}


UPLOAD_DIR="app/uploads"
os.makedirs(UPLOAD_DIR,exist_ok=True)

@router.post("/upload",tags=["Upload Files"])
async def upload_file(file:UploadFile=File(...),current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):
    task=db.query(TaskDB).filter(TaskDB.owner_email==current_user.email).first()
    
    unique_name=f"{uuid4()}_{file.filename}"
    

    file_path=f"{UPLOAD_DIR}/{unique_name}"
        

    

    with open (file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
    
    return{
            "filename":unique_name,
            "url":f"/uploads/{unique_name}"
            }

@router.get("/admin",tags=["Admin"])
async def admin_panel(admin=Depends(require_admin)):

    return {"message":"Welcome Admin" }

@router.post( "/forgot-password")
async def forgot_password(data:ForgotPasswordRequest,db:Session=Depends(get_db)):

    user=(db.query(UserDB).filter(UserDB.email == data.email).first())

    if not user:

        raise HTTPException(status_code=404,detail="User not found")

    token = create_reset_token( user.email)
    return { "reset_token": token }

@router.post( "/reset-password")
async def reset_password(data:ResetPasswordRequest,db:Session=Depends(get_db)):

    

    email=verify_token(data.token)

    user=(db.query(UserDB) .filter( UserDB.email == email) .first())

    if not user:

        raise HTTPException(status_code=404, detail="User not found")
    user.password = hash_password(data.new_password)

    db.commit()

    return {"message":"Password updated" }

@router.get("/redis-check")

async def redis_check():
    return{"redis":redis_client.ping()}
