from fastapi import APIRouter, Depends
from app.schemas.authentication import LoginRequest
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.user import User
from app.schemas.user import UserResponse
from app.utils.jwt import create_access_token
from app.utils.password import verify_password


router = APIRouter(prefix="/authentication", tags=["Authentication"])

@router.post("/login")
def login(login_request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == login_request.username).first()

    
    if not user or not verify_password(login_request.password, user.password):
        return {
            "code": 400,
            "message": "Invalid username or password",
        }
    
    if user.status != 1:
        return {
            "code": 403,
            "message": "User account is inactive",
        }


    token = create_access_token(user.id)
    return {
        "code": 200,
        "message": "Login successful",
        "data": {"token": token, "user": UserResponse.model_validate(user)}
    }