from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Float, ForeignKey
from src.storage_engine.models.base import Base

class Odds(Base):
    __tablename__ = "odds"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    fixture_id: Mapped[int] = mapped_column(ForeignKey("fixtures.id"))
    bookmaker: Mapped[str] = mapped_column(String(100)) # Ej. Bet365, Caliente
    market: Mapped[str] = mapped_column(String(100))    # Ej. Match Winner, Over 2.5
    label: Mapped[str] = mapped_column(String(50))      # Ej. Home, Draw, Away
    value: Mapped[float] = mapped_column(Float)         # Cuota decimal Ej. 2.10