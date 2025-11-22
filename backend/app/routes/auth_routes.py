from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
# from fastapi.security import OAuth2PasswordRequestForm
from app.controllers import auth_controller
from app.database import get_db
from app.schemas import UserCreate, LoginRequest
from app import auth_utils

router = APIRouter()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return auth_controller.create_user(user, db)

@router.post("/login")
def login(form_data: LoginRequest, db: Session = Depends(get_db)):
    user = auth_controller.authenticate_user(form_data.email, form_data.password, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="Invalid credentials")
    token = auth_utils.create_access_token(user.id)
    refresh_token = auth_utils.create_refresh_token(user.id)
    return {"access_token": token, 'refresh_token': refresh_token, "token_type": "bearer",  "user": user}

@router.post("/refresh")
def refresh_token(refresh_token: str):
    payload = auth_utils.verify_token(refresh_token, "refresh")
    user_id = int(payload.get("sub"))
    new_access_token = auth_utils.create_access_token(user_id)
    return {"access_token": new_access_token, "token_type": "bearer"}
