from .database import engine, Base, get_db
from . import models, schemas, crud, auth, dependencies
from .config import settings  # Добавлено
