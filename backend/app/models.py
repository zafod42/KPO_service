from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from app.database import Base

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    login = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

class Book(Base):
    __tablename__ = "books"
    id = Column(String(50), primary_key=True, index=True)
    title = Column(String)
    authors = Column(JSONB)
    isbn = Column(String(20))
    genres = Column(JSONB)

class Reading(Base):
    __tablename__ = "readings"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    book_id = Column(String(50), ForeignKey("books.id"), nullable=False)
    read_date = Column(Date)
