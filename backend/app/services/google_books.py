import httpx
from app.config import settings
from fastapi import HTTPException

class GoogleBooksService:
    def __init__(self):
        self.base_url = "https://www.googleapis.com/books/v1/volumes"
        self.api_key = settings.GOOGLE_BOOKS_API_KEY
    
    async def get_book_details(self, book_id: str):
        """Получение полных данных о книге по ID"""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/{book_id}",
                params={"key": self.api_key}
            )
            
            if response.status_code == 404:
                raise HTTPException(status_code=404, detail="Book not found")
            
            response.raise_for_status()
            return self._transform_response(response.json())
    
    async def search_books(self, query: str, max_results: int = 5):
        """Поиск книг по различным критериям"""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.base_url,
                params={
                    "q": query,
                    "key": self.api_key,
                    "maxResults": max_results,
                    "projection": "lite"
                }
            )
            response.raise_for_status()
            return [self._transform_response(item) for item in response.json().get("items", [])]
    
    def _transform_response(self, book_data: dict):
        """Преобразование ответа Google в стандартный формат"""
        volume_info = book_data.get("volumeInfo", {})
        return {
            "id": book_data["id"],
            "title": volume_info.get("title", "Unknown Title"),
            "authors": volume_info.get("authors", []),
            "publisher": volume_info.get("publisher"),
            "published_date": volume_info.get("publishedDate"),
            "description": volume_info.get("description"),
            "isbn": self._extract_isbn(volume_info.get("industryIdentifiers", [])),
            "page_count": volume_info.get("pageCount"),
            "categories": volume_info.get("categories", []),
            "thumbnail": volume_info.get("imageLinks", {}).get("thumbnail"),
            "language": volume_info.get("language")
        }
    
    def _extract_isbn(self, identifiers):
        for id in identifiers:
            if id["type"] in ["ISBN_13", "ISBN_10"]:
                return id["identifier"]
        return None
