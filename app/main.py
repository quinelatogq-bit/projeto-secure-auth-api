from fastapi import FastAPI
from app.routes import auth

app = FastAPI()

app.include_router(auth.router)

@app.get("/")
def home():
    return {"msg": "SecureAuth API rodando"}
