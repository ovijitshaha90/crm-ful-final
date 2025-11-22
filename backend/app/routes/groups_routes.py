from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.controllers import post_category_controller
from app.database import get_db
# from app.schemas import TodoCreate, TodoUpdate
import os
from app import models, schemas, auth_utils
from sqlalchemy import  func
from datetime import datetime
import json



router = APIRouter()

@router.get("/")
async def list_all( user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    results = (
        db.query(
            models.Groups.id,
            models.Groups.name,
            models.Groups.created_at,
            func.count(models.UsersGroups.user_id).label("user_count")
        )
        .outerjoin(models.UsersGroups, models.Groups.id == models.UsersGroups.group_id)  
        .group_by(models.Groups.id, models.Groups.name, models.Groups.created_at)
        .all()
    )
    return [
        {
            "id": group.id,
            "name": group.name,
            "created_at": group.created_at,
            "user_count": group.user_count
        }
        for group in results
    ]

@router.get("/single/{id}")
async def get_item(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    qData = db.query(models.Groups).filter(models.Groups.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Group with '{id}' not found"
        )
    return qData

@router.post("/")
async def create_item(data: schemas.Group, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    if data.permissions == 1:
        data.permissions =  {"admin": data.permissions}
    qData = models.Groups(
            name=data.name,
            permissions=json.dumps(data.permissions),  # 🔹 store as JSON string
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
    db.add(qData)
    db.commit()
    db.refresh(qData)
    return qData

@router.put("/{id}")
async def update_item(id: int, data: schemas.Group, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query( models.Groups).filter( models.Groups.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Group with id {id} not found"
        )
    
    if data.permissions == 1:
        data.permissions =  json.dumps({"admin": data.permissions})
    else:
        data.permissions =  ''
        
    qData.name = data.name
    qData.permissions = data.permissions
    qData.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(qData)
    return qData

@router.delete("/{id}")
def delete_item(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query(models.Groups).filter(models.Groups.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Group with id {id} not found"
        )

    # check ownership
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to delete this post"
    #     )

    db.delete(qData)
    db.commit()

    return qData
