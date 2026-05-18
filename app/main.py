from fastapi import FastAPI
from app.database.db import engine, Base
from app.models.user_model import user

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = 'FinShield API',
    description="AI-powered customer risk assessment backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "FinShield API Running Successfully"
    }
