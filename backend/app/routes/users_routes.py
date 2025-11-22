import string
from fastapi import APIRouter, Depends, HTTPException, status, Query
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
import json
from passlib.hash import bcrypt
from sqlalchemy.exc import SQLAlchemyError



router = APIRouter()

@router.get("/")
def list_all(page: int = Query(1, ge=1), limit: int = Query(15, ge=1), withTrashed: bool = Query(False), onlyTrashed: bool = Query(False), user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    query = db.query(models.Users)
    
    if onlyTrashed:
        query = query.filter(models.Users.deleted_at.isnot(None))
    elif not withTrashed:
        query = query.filter(models.Users.deleted_at.is_(None))
    total = query.count() 
    data = query.offset(offset).limit(limit).all()
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "pages": (total + limit - 1) // limit,  # total pages
        "items": data
    }

@router.get("/single/{id}")
def get_item(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    category = db.query(models.Users).filter(models.Users.id == id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with '{id}' not found"
        )
    return category

@router.get("/group/{id}")
def get_igroup(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    category = db.query(models.UsersGroups).filter(models.UsersGroups.user_id == id).all()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with '{id}' not found"
        )
    return category



@router.post("/")
def create_item(data: schemas.UserCreate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    if data.admin != 0:
        prdata = json.dumps({"superuser": data.superuser, "admin": data.admin})
    else:
        prdata = json.dumps({"superuser": data.superuser})

    hashed_password = bcrypt.hash(data.password)
    
    qData = models.Users(
    first_name = data.first_name,
    last_name = data.last_name,
    email = data.email,
    password = hashed_password,
    activated = data.activated,
    permissions= prdata,
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow())
    db.add(qData)
    db.commit()
    db.refresh(qData)

    # Insert into pivot table
    for group_id in data.group:
        pivot = models.UsersGroups(user_id=qData.id, group_id=group_id)
        db.add(pivot)

    db.commit()

    return {"user": qData, "groups": data.group}

@router.put("/{id}")
def update_item(id: int, data: schemas.UserCreate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    try:
        user = db.query( models.Users).filter( models.Users.id == id).first()
        
        if not user:
                raise HTTPException(status_code=404, detail="User not found")
        
        if data.admin != 0:
            prdata = json.dumps({"superuser": data.superuser, "admin": data.admin})
        else:
            prdata = json.dumps({"superuser": data.superuser})

        user.first_name = data.first_name
        user.last_name = data.last_name
        user.email = data.email
        user.activated = data.activated
        user.permissions = prdata
        user.updated_at = datetime.utcnow()

        # ✅ Only update password if not null
        if data.password:
            hashed_password = bcrypt.hash(data.password)
            user.password = hashed_password
        
        if data.group is not None:
            # Get current group ids
            existing_group_ids = [g.group_id for g in db.query(models.UsersGroups)
                                  .filter(models.UsersGroups.user_id == user.id).all()]

            # Groups to remove
            groups_to_remove = set(existing_group_ids) - set(data.group)
            if groups_to_remove:
                db.query(models.UsersGroups).filter(
                    models.UsersGroups.user_id == user.id,
                    models.UsersGroups.group_id.in_(groups_to_remove)
                ).delete(synchronize_session=False)

            # Groups to add
            groups_to_add = set(data.group) - set(existing_group_ids)
            for group_id in groups_to_add:
                db.add(models.UsersGroups(user_id=user.id, group_id=group_id))

        db.commit()
        db.refresh(user)

        return {"user": user, "groups": data.group}

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
    

@router.delete("/{id}/{type}")
def delete_item(id: int, type: str,  user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query(models.Users).filter(models.Users.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Users with id {id} not found"
        )

    # check ownership
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to delete this post"
    #     )
    qData.deleted_at = None if type == "Restore" else datetime.utcnow()
    qData.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(qData)

    return qData
