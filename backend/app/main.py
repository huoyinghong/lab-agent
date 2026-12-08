from fastapi import FastAPI
from app.model.user import User
from app.database import Base, engine
from app.api.authentication import router as auth_router


app = FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(auth_router)



@app.get("/")
def root():
    return {"message": "Hello, World!"}