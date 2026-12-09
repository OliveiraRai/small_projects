from fastapi import FastAPI
from app.routers import test

app = FastAPI()

app.include_router(test.router)

@app.get("/health", tags=['Health'])
def health_check():
    return {"status": "ok"}