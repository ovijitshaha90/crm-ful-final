from pyexpat import model
from unicodedata import category
from fastapi import APIRouter, Query, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas, auth_utils
from sqlalchemy import desc , or_
from typing import Annotated
import random
from datetime import datetime



router = APIRouter()

def to_dict(obj):
    return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}

@router.get("/")
def list_posts(page: int = Query(1, ge=1), limit: int = Query(10, ge=1, le=100), search: str | None = Query(None, description="Search posts by title "), category_id: int | None = Query(None, description="Filter posts by category"), user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    query = db.query(models.Posts)
    # 🔎 Apply search filter
    if search:
        query = query.filter(
            or_(
                models.Posts.title.ilike(f"%{search}%"),
                # models.Posts.content.ilike(f"%{search}%")
            )
        )
        # 📂 Filter by category (via pivot table)
    if category_id:
        query = query.join(models.PostPostcategory).filter(
            models.PostPostcategory.postcategory_id == category_id
        )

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
def get_post(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    # if id.isdigit():
    #     post = db.query(models.Posts).filter(models.Posts.id == id).first()
    # else :
    #     post = db.query(models.Posts).filter(models.Posts.slug == id).first()
    post = db.query(models.Posts).filter(models.Posts.id == id).first()
    # postCategory = db.query(models.PostPostcategory).filter(models.PostPostcategory.post_id == post.id).first()
    # category =  db.query(models.Postcategories).filter(models.Postcategories.id == postCategory.id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with slug '{id}' not found"
        )
    
     # Fetch category names
    categories = (
        db.query(models.Postcategories)
        .join(models.PostPostcategory, models.Postcategories.id == models.PostPostcategory.postcategory_id)
        .filter(models.PostPostcategory.post_id == post.id)
        .all()
    )
    author = db.query(models.Users).filter(models.Users.id == post.user_id).first()


    # category_list = [c.name for c in categories]
    return {'post': post, 'category': categories, 'author':  author}

@router.post("/")
def create_todo(post: schemas.PostCreate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    dt = post.dict()
    cat_id = dt.pop('cat')
    dt['slug'] = f"resource{random.randint(5, 999)}"
    dt['user_id'] = user_id
    db_post = models.Posts(**dt, created_at=datetime.utcnow(),
    updated_at=datetime.utcnow())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)

    postcat = models.PostPostcategory(post_id=db_post.id, postcategory_id=cat_id)
    db.add(postcat)
    db.commit()
    db.refresh(postcat)
    return to_dict(db_post)

@router.put("/edit/{id}")
def update_todo(id: int, post: schemas.PostUpdate, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    dt = post.dict()
    cat_id = dt.pop('cat')
    singlePost = db.query(models.Posts).filter(models.Posts.id == id).first()
    if not singlePost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with slug '{id}' not found"
        )
    
    # check ownership (optional, if only owners can edit)
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to update this post"
    #     )
    singlePost.title = post.title
    singlePost.content = post.content
    singlePost.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(singlePost)


    postcat = db.query( models.PostPostcategory).filter( models.PostPostcategory.post_id == id).first()
    if postcat.postcategory_id != cat_id:
        postcat.postcategory_id = cat_id
        db.commit()
        db.refresh(postcat)
    return to_dict(singlePost)

@router.delete("/delete/{id}")
def delete_todo(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    singlePost = db.query(models.Posts).filter(models.Posts.id == id).first()
    if not singlePost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id {id} not found"
        )

    # check ownership
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to delete this post"
    #     )
    db.query(models.PostPostcategory).filter(
        models.PostPostcategory.post_id == singlePost.id
    ).delete()

    db.delete(singlePost)
    db.commit()

    return to_dict(singlePost)
