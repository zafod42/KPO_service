from app.services.google_books import GoogleBooksService
from fastapi import Query
from typing import Optional

def pagination_params(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000)
):
    return {"skip": skip, "limit": limit}

def book_search_params(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    genre: Optional[str] = Query(None)
):
    return {"title": title, "author": author, "genre": genre}


def get_google_books_service():
    return GoogleBooksService()
