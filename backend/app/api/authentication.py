from fastapi import APIRouter, Depends
from app.schemas.authentication import LoginRequest, LoginResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.model.user import User
from app.schemas.user import UserResponse
from app.utils.jwt import create_access_token
from app.utils.password import verify_password
from app.common.response import Response
from app.common.exception import BusinessException

router = APIRouter(prefix="/authentication", tags=["Authentication"])

@router.post("/login")
def login(login_request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == login_request.username).first()

    #Password and Username verification
    if not user or not verify_password(login_request.password, user.password):
        raise BusinessException(message="Invalid username or password")

    #User status verification
    if user.status != 1:
        raise BusinessException(message="User account is inactive or banned")


    token = create_access_token(user.id)
    return Response.success(message = "Login successful", data = LoginResponse(token=token, user=UserResponse.model_validate(user)))   