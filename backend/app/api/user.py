from fastapi import APIRouter, Depends
from app.model.user import User
from app.dependencies.authentication import get_current_user
from app.schemas.user import UserResponse
    

router = APIRouter(prefix="/user", tags=["User_info"])

@router.get("/info")
def get_user_info(current_user: User = Depends(get_current_user)):
    return {
        "code": 200,
        "message": "User info retrieved successfully",
        "data": {
            "user": UserResponse.model_validate(current_user)# sql orm obj  -> Pydantic obj
        }
    }