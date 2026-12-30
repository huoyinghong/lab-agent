from sqlalchemy.orm import Session
from app.model.user import User
from app.schemas.user import UserResponse
from app.schemas.authentication import LoginRequest, LoginResponse, RegisterRequest
from app.utils.password import verify_password
from app.common.exception import BusinessException
from app.utils.jwt import create_access_token
from backend.app.utils import password



def login(db: Session, data: LoginRequest):
    user = db.query(User).filter(User.username == data.username).first()

    #Password and Username verification
    if not user or not verify_password(data.password, user.password):
        raise BusinessException(message="Invalid username or password")

    #User status verification
    if user.status != 1:
        raise BusinessException(message="User account is inactive or banned")


    token = create_access_token(user.id)
    return LoginResponse(token=token, user=UserResponse.model_validate(user))


def register(db: Session, data: RegisterRequest):
    if (db.query(User).filter(User.username == data.username).first()):
        raise BusinessException(message = "Username already exist")

    user_model = User(
        username = data.username,
        password = data.password,
        name = data.name or data.username,
        role = "student",
        status = 1
    )

    db.add(user_model)
    db.commit()
    db.refresh(user_model)