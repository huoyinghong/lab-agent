from fastapi import APIRouter, Depends
from app.schemas.authentication import LoginRequest, RegisterRequest
from sqlalchemy.orm import Session
from app.database import get_db
from app.common.response import Response
from backend.app.services import auth_service


router = APIRouter(prefix="/authentication", tags=["Authentication"])

@router.post("/login")
def login(login_request: LoginRequest, db: Session = Depends(get_db)):
    result = auth_service.login(db, login_request)
    
    return Response.success(message = "Login successful", data = result)



@router.post("/register")
def register(register_request: RegisterRequest, db: Session = Depends(get_db)):
    auth_service.register(db, register_request)
    
    return Response.success(message = "Register successful")