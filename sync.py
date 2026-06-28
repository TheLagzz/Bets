import os
from sports_engine.storage_engine.database.session import SessionLocal, engine
from sports_engine.storage_engine.models.base import Base

# Modelos
import sports_engine.storage_engine.models.league
import sports_engine.storage_engine.models.season
import sports_engine.storage_engine.models.team
import sports_engine.storage_engine.models.fixture
import sports_engine.storage_engine.models.fixture_stats
import sports_engine.storage_engine.models.odds

# Servicio
from sports_engine.data_engine.sync_service import SyncService

def main():
    print("Inicializando Data Warehouse SQLite...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    API_KEY = "tu_api_key_aqui"
    syncer = SyncService(db_session=db, api_key=API_KEY)
    
    try:
        syncer.run_full_sync()
    finally:
        db.close()
        print("Conexión cerrada.")

if __name__ == "__main__":
    main()