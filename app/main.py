from fastapi import FastAPI

app = FastAPI(
    title = 'Finshield API',
    description="AI-powered customer risk assessment backend",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "FinShield API Running Successfully"
    }
