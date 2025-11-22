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
def list_all(user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    data = db.query(models.Referrals).order_by(desc(models.Referrals.id)).all()
    return data


@router.get("/single/{id}")
def get_item(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    category = db.query(models.Referrals).filter(models.Referrals.id == id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Referrals with '{id}' not found"
        )
    return category

@router.post("/")
def create_item(data: schemas.Referrals, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    dist = db.query(models.Districts).filter(models.Districts.id == data.district_id).first()
    thana = db.query(models.Thanas).filter(models.Thanas.id == data.thana_id).first()
    data.district_name = dist.name
    data.thana_name = thana.name
    qData = models.Referrals(**data.dict(), created_at=datetime.utcnow(),
    updated_at=datetime.utcnow())
    db.add(qData)
    db.commit()
    db.refresh(qData)
    return qData

@router.put("/{id}")
def update_item(id: int, data: schemas.Referrals, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query( models.Referrals).filter( models.Referrals.id == id).first()
    
    if qData.district_id != data.district_id:
        dist = db.query(models.Districts).filter(models.Districts.id == data.district_id).first()
        qData.district_id = data.district_id
        qData.district_name = dist.name

    if qData.thana_id != data.thana_id:
        dist = db.query(models.Thanas).filter(models.Thanas.id == data.thana_id).first()
        qData.thana_id = data.thana_id
        qData.thana_name = dist.name

    qData.name = data.name
    qData.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(qData)
    return qData

@router.delete("/{id}")
def delete_item(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query(models.Referrals).filter(models.Referrals.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Referrals with id {id} not found"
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
