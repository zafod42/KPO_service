import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from testcontainers.postgres import PostgresContainer
from unittest.mock import AsyncMock, MagicMock

from app.main import app
from app.database import get_db, Base
from app.config import settings
from app.services.google_books import GoogleBooksService
from app.dependencies import get_google_books_service


TEST_DATABASE_URL = settings.DATABASE_URL 
engine = create_engine(
    TEST_DATABASE_URL,
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():

        # Создаем таблицы
        Base.metadata.create_all(bind=engine)
        
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()
            Base.metadata.drop_all(bind=engine)

# Мокируем Google Books API
@pytest.fixture(scope="session")
def mock_google_service():
    mock = MagicMock(spec=GoogleBooksService)
    
    # Мокируем успешный ответ
    mock_book = {
        "id": "google_book_123",
        "title": "Mocked Book",
        "authors": ["Mocked Author"],
        "description": "Mocked description"
    }
    
    mock.get_book_details = AsyncMock(return_value=mock_book)
    mock.search_books = AsyncMock(return_value=[mock_book])
    
    return mock

@pytest.fixture(scope="function")
def client(db, mock_google_service):
    # Переопределяем зависимость базы данных
    def override_get_db():
        try:
            yield db
        finally:
            db.close()

     # Переопределяем Google Books Service
    def override_google_service():
        return mock_google_service
    
    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_google_books_service] = override_google_service

    yield TestClient(app)

    # app.dependency_overrides.clear()

@pytest.fixture
def test_user(client):
    user_data = {"login": "testuser", "password": "testpass"}
    response = client.post("/users/", json=user_data)
    return response.json()

@pytest.fixture
def auth_token(client, test_user):
    response = client.post(
        "/token",
        data={"username": "testuser", "password": "testpass"}
    )
    return response.json()["access_token"]

# Фикстура тестового чтения
@pytest.fixture
def test_reading(client, auth_token):
    reading_data = {
        "google_books_id": "google_book_123",
        "read_date": "2023-01-01",
        "user_notes": "Test notes"
    }
    response = client.post(
        "/readings/",
        json=reading_data,
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    return response.json()
