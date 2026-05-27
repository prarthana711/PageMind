from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.book import Book
from app.schemas.book_schema import BookCreate

router = APIRouter(prefix="/books")

@router.post("/")
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):

    new_book = Book(
        title=book.title,
        author=book.author,
        genre=book.genre
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book

@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
):

    book = db.query(Book).filter(
        Book.id == book_id
    ).first()

    db.delete(book)
    db.commit()

    return {"message": "Book deleted"}

@router.put("/{book_id}")
def update_progress(
    book_id: int,
    progress: int,
    db: Session = Depends(get_db)
):

    book = db.query(Book).filter(
        Book.id == book_id
    ).first()

    book.progress = progress

    db.commit()

    return book

@router.get("/")
def get_books(
    db: Session = Depends(get_db)
):
    return db.query(Book).all()
