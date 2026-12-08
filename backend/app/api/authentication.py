from fastapi import APIRouter, Depends
from app.schemas.authentication import LoginRequest
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.user import User
from app.schemas.user import UserResponse

router = APIRouter(prefix="/api/authentication", tags=["Authentication"])

@router.post("/login")
def login(login_request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == login_request.username).first()

    if user != None and user.password == login_request.password:
        return {
            "code": 200,
            "message": "Login successful",
            "data": UserResponse.model_validate(user)
        }
    return {
        "code": 400,
        "message": "Invalid username or password",
    }