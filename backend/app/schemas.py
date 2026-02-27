from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import List, Optional, Dict

class UserBase(BaseModel):
    login: str = Field(..., min_length=3, max_length=50)

class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=255)

class User(UserBase):
    id: int
    class Config:
        orm_mode = True

class Author(BaseModel):
    name: str

class Genre(BaseModel):
    name: str

class BookBase(BaseModel):
    title: Optional[str] = None
    authors: Optional[List[Author]] = None
    isbn: Optional[str] = None
    genres: Optional[List[Genre]] = None

class BookCreate(BookBase):
    id: str = Field(..., min_length=1, max_length=50)

class Book(BookBase):
    id: str
    class Config:
        orm_mode = True
        from_attributes = True

class PaginationMeta(BaseModel):
    total: int
    skip: int
    limit: int


class PaginatedBookResponse(BaseModel):
    data: List[Book]
    meta: PaginationMeta

class ReadingBase(BaseModel):
    book_id: str
    read_date: Optional[date] = None

class ReadingCreate(ReadingBase):
    pass

class Reading(ReadingBase):
    id: int
    user_id: int
    class Config:
        orm_mode = True

class EnrichedReading(BaseModel):
    id: int
    read_date: Optional[date]
    book: dict

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    login: Optional[str] = None
