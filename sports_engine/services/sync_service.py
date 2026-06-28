from sqlalchemy.orm import Session
from src.api.football_client import APIFootballClient
from src.repositories.league_repository import LeagueRepository

class SyncService:
    def __init__(self, db_session: Session, api_key: str):
        # Inyectamos las dependencias
        self.client = APIFootballClient(api_key)
        self.league_repo = LeagueRepository(db_session)

    def sync_leagues(self):
        """Descarga ligas desde la API y las inserta/actualiza en SQLite."""
        print("Sincronizando ligas desde API-Football...")
        try:
            api_data = self.client.get_leagues(country="Mexico")
            
            for item in api_data:
                league_info = item["league"]
                country_info = item["country"]
                
                self.league_repo.create_or_update(
                    id_api=league_info["id"],
                    name=league_info["name"],
                    country=country_info["name"],
                    logo=league_info["logo"]
                )
            print(f"Ligas sincronizadas correctamente: {len(api_data)} encontradas.")
        except Exception as e:
            print(f"Error al consultar la API: {e}")

    def run_full_sync(self):
        """Ejecuta el pipeline completo de extracción de datos."""
        self.sync_leagues()
        # En el futuro agregaremos aquí:
        # self.sync_teams()
        # self.sync_seasons()
        # self.sync_fixtures()