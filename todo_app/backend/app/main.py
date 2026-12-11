from fastapi import FastAPI
from app.routers import Item

app = FastAPI()

app.include_router(Item.router)

@app.get("/health", tags=['Health'])
def health_check():
    return {"status": "ok"}