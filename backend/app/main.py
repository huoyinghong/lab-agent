from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from app.model.user import User
from app.database import Base, engine
from app.api import api
from app.common.exception import (
    BusinessException,
    business_exception_handler,
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler,
)


app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(api)
app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

@app.get("/")
def root():
    return {"message": "Hello, World!"}

