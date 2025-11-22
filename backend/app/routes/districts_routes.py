from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.controllers import post_category_controller
from app.database import get_db
# from app.schemas import TodoCreate, TodoUpdate
import os
from app import models, schemas, auth_utils
from sqlalchemy import desc
from datetime import datetime



router = APIRouter()

@router.get("/")
def list_category(user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    qData = db.query(models.Districts).order_by(desc(models.Districts.id)).all()
    return qData


@router.get("/single/{id}")
def get_post(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    qData = db.query(models.Districts).filter(models.Districts.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Districts with '{id}' not found"
        )
    return qData

@router.post("/")
def create_category(data: schemas.Districts, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = models.Districts(**data.dict(), created_at=datetime.utcnow(),
    updated_at=datetime.utcnow())
    db.add(qData)
    db.commit()
    db.refresh(qData)
    return qData

@router.put("/{id}")
def update_todo(id: int, data: schemas.Districts, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query( models.Districts).filter( models.Districts.id == id).first()
    
    qData.name = data.name
    qData.division = data.division
    qData.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(qData)
    return qData

@router.delete("/{id}")
def delete_todo(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query(models.Districts).filter(models.Districts.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Districts with id {id} not found"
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
