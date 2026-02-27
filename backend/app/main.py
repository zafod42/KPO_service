from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, books, readings, auth
from app.database import engine, Base
from . import models

# Создание таблиц в БД
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BookTracker API",
    version="1.0.0",
    openapi_url="/api/v1/openapi.json",
    swagger_ui_init_oauth={
        "appName": "BookTracker API",
        "scopes": "read write",
    },
    swagger_ui_parameters={
        "docExpansion": "none",
        "operationsSorter": "method",
        "defaultModelsExpandDepth": -1,
        "displayRequestDuration": True,
        "filter": True,
    },
)

# Подключение роутеров
app.include_router(auth.router)
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(books.router, prefix="/books", tags=["books"])
app.include_router(readings.router, prefix="/readings", tags=["readings"])

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to BookTracker API"}
