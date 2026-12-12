from fastapi import FastAPI
from app.model.user import User
from app.database import Base, engine
from app.api import api


app = FastAPI()
Base.metadata.create_all(bind=engine)


app.include_router(api)
@app.get("/")
def root():
    return {"message": "Hello, World!"}

