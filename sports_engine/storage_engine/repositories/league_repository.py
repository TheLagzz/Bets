from sqlalchemy.orm import Session
from src.models.league import League

class LeagueRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_api_id(self, id_api: int) -> League | None:
        """Busca si la liga ya existe en nuestra base de datos."""
        return self.db.query(League).filter(League.id_api == id_api).first()

    def create_or_update(self, id_api: int, name: str, country: str, logo: str) -> League:
        """Crea la liga si es nueva, o la actualiza si ya existe."""
        league = self.get_by_api_id(id_api)
        if not league:
            # Es nueva, la creamos
            league = League(id_api=id_api, name=name, country=country, logo=logo)
            self.db.add(league)
        else:
            # Ya existe, solo actualizamos datos que pudieron cambiar
            league.name = name
            league.logo = logo
            
        self.db.commit()
        self.db.refresh(league)
        return league