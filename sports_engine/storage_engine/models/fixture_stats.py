from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, ForeignKey
from src.storage_engine.models.base import Base

class FixtureStatistics(Base):
    __tablename__ = "fixture_statistics"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    fixture_id: Mapped[int] = mapped_column(ForeignKey("fixtures.id"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    
    shots: Mapped[int] = mapped_column(Integer, nullable=True)
    shots_on_goal: Mapped[int] = mapped_column(Integer, nullable=True)
    corners: Mapped[int] = mapped_column(Integer, nullable=True)
    yellow_cards: Mapped[int] = mapped_column(Integer, nullable=True)
    red_cards: Mapped[int] = mapped_column(Integer, nullable=True)
    possession: Mapped[int] = mapped_column(Integer, nullable=True) # Porcentaje 0-100