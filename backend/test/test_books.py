from fastapi import HTTPException

def test_search_books(client, mock_google_service):
    response = client.get("/books/search?query=mocked")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["id"] == "google_book_123"
    assert data[0]["title"] == "Mocked Book"
    
    # Проверяем, что мок был вызван с правильными параметрами
    mock_google_service.search_books.assert_called_with("mocked", 5)

def test_get_book_details(client, mock_google_service):
    response = client.get("/books/google_book_123")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "google_book_123"
    assert data["title"] == "Mocked Book"
    
    # Проверяем вызов сервиса
    mock_google_service.get_book_details.assert_called_with("google_book_123")

def test_get_book_details_not_found(client, mock_google_service):
    # Настраиваем мок для возврата ошибки
    mock_google_service.get_book_details.side_effect = HTTPException(
        status_code=404, detail="Book not found"
    )
    
    response = client.get("/books/invalid_id")
    
    assert response.status_code == 404
    assert "Book not found" in response.json()["detail"]
