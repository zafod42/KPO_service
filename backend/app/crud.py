from sqlalchemy.orm import Session
from . import models, schemas
from app.auth import get_password_hash

# Users
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_login(db: Session, login: str):
    return db.query(models.User).filter(models.User.login == login).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(login=user.login, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Books
def get_book(db: Session, book_id: str):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def search_books(
    db: Session,
    title: str = None,
    author: str = None,
    genre: str = None,
    skip: int = 0,
    limit: int = 100
):
    query = db.query(models.Book)
    
    if title:
        query = query.filter(models.Book.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(models.Book.authors.contains([{"name": author}]))
    if genre:
        query = query.filter(models.Book.genres.contains([{"name": genre}]))
    
    total = query.count()
    books = query.offset(skip).limit(limit).all()
    
    return {
        "data": [book for book in books],
        "meta": {"total": total, "skip": skip, "limit": limit}
    }

# Readings
def create_reading(db: Session, reading: schemas.ReadingCreate, user_id: int):
    db_reading = models.Reading(**reading.dict(), user_id=user_id)
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading

def get_user_readings(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    readings = (
        db.query(models.Reading)
        .filter(models.Reading.user_id == user_id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    
    # Добавляем информацию о книге
    for reading in readings:
        reading.book = get_book(db, reading.book_id)
    
    return readings

def get_reading(db: Session, reading_id: int):
    reading = (
        db.query(models.Reading)
        .filter(models.Reading.id == reading_id)
        .first()
    )
    return reading

def delete_reading(db: Session, reading_id: int):
    db_reading = db.query(models.Reading).filter(models.Reading.id == reading_id).first()
    if db_reading:
        db.delete(db_reading)
        db.commit()
        return True
    return False
