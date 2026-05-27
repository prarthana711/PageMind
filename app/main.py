from fastapi import FastAPI
from app.database import engine
from app.models.book import Book
from app.routes.books import router
from app.database import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "PageMind API running"}