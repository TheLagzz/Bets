from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Configuramos SQLite. Creará un archivo llamado "data_engine.db" en tu proyecto.
DATABASE_URL = "sqlite:///data_engine.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Generador para inyectar la sesión en los servicios."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()