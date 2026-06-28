from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer
from typing import List
from src.models.base import Base

class League(Base):
    __tablename__ = "leagues"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_api: Mapped[int] = mapped_column(unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100))
    country: Mapped[str] = mapped_column(String(100))
    logo: Mapped[str] = mapped_column(String(255), nullable=True)

    # Relación: Una liga tiene muchas temporadas
    seasons: Mapped[List["Season"]] = relationship(back_populates="league")