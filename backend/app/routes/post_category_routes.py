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
    data = db.query(models.Postcategories).order_by(desc(models.Postcategories.id)).all()
    return data


@router.get("/single/{id}")
def get_post(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    category = db.query(models.Postcategories).filter(models.Postcategories.id == id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with '{id}' not found"
        )
    return category

@router.post("/")
def create_category(cat: schemas.CategoryCreate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    category = models.Postcategories(**cat.dict(), created_at=datetime.utcnow(),
    updated_at=datetime.utcnow())
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.put("/{id}")
def update_todo(id: int, cat: schemas.CategoryUpdate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    postcat = db.query( models.Postcategories).filter( models.Postcategories.id == id).first()
    
    postcat.name = cat.name
    postcat.description = cat.description
    postcat.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(postcat)
    return postcat

@router.delete("/delete/{id}")
def delete_todo(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    category = db.query(models.Postcategories).filter(models.Postcategories.id == id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with id {id} not found"
        )

    # check ownership
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to delete this post"
    #     )

    db.delete(category)
    db.commit()

    return category
