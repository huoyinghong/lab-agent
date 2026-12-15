from fastapi import HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.common.response import Response

class BusinessException(Exception):
    def __init__(self, message: str, code: int = 400):
        self.code = code
        self.message = message
        super().__init__(message)

async def business_exception_handler(request: Request, exc: BusinessException):
    return JSONResponse(
        status_code=200,
        content=Response.error(code=exc.code, message=exc.message).model_dump()#Convert to dictionary
    )

async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=Response.error(code=exc.status_code, message=exc.detail).model_dump()#Convert to dictionary
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):#Parameter validation errors 
    return JSONResponse(
        status_code=422,
        content=Response.error(code=422, message="Request Validation Error").model_dump()#Convert to dictionary
    )

async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=Response.error(code=500, message="Internal Server Error").model_dump()#Convert to dictionary
    )