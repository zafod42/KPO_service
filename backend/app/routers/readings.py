from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud  # Изменено
from app.database import get_db  # Изменено
from app import dependencies  # Изменено
from app import auth
from app.services.google_books import GoogleBooksService
from app.dependencies import get_google_books_service

router = APIRouter()

@router.post("/", response_model=schemas.Reading, status_code=201)
async def create_reading(
    reading: schemas.ReadingCreate,
    db: Session = Depends(get_db),
    token: str = Depends(auth.oauth2_scheme),
    current_user: schemas.User = Depends(auth.get_current_user),
    service: GoogleBooksService = Depends(get_google_books_service)
):
    # Проверка существования книги

    try:
        await service.get_book_details(reading.book_id)
    except HTTPException:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return crud.create_reading(
        db=db,
        reading=reading,
        user_id=current_user.id
    )

@router.get("/user/me", response_model=list[schemas.Reading])
async def read_my_readings(
    db: Session = Depends(get_db),
    token: str = Depends(auth.oauth2_scheme),
    current_user: schemas.User = Depends(auth.get_current_user),
    pagination: dict = Depends(dependencies.pagination_params),
    service: GoogleBooksService = Depends(get_google_books_service)
):
    return crud.get_user_readings(
        db,
        user_id=current_user.id,
        skip=pagination["skip"],
        limit=pagination["limit"]
    )

@router.delete("/{reading_id}", status_code=204)
def delete_reading(
    reading_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(auth.oauth2_scheme),  
    current_user: schemas.User = Depends(auth.get_current_user)
):
    reading = crud.get_reading(db, reading_id)
    if not reading:
        raise HTTPException(status_code=404, detail="Reading not found")
    if reading.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Permission denied")
    
    crud.delete_reading(db, reading_id)
    return
