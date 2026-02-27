from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_google_books_service
from app.services.google_books import GoogleBooksService

router = APIRouter()

@router.get("/search")
async def search_books(
    query: str,
    max_results: int = 5,
    service: GoogleBooksService = Depends(get_google_books_service)
):
    return await service.search_books(query, max_results)

@router.get("/{book_id}")
async def get_book(
    book_id: str,
    service: GoogleBooksService = Depends(get_google_books_service)
):
    try:
        return await service.get_book_details(book_id)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Error fetching book details")

