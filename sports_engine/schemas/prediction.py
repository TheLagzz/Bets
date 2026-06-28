from pydantic import BaseModel, Field
from typing import List

class MatrizProbabilidad(BaseModel):
    matriz: List[List[float]]
    max_goles: int

class Resultado1X2(BaseModel):
    victoria_local: float = Field(ge=0.0, le=100.0)
    empate: float = Field(ge=0.0, le=100.0)
    victoria_visitante: float = Field(ge=0.0, le=100.0)
    marcador_mas_probable: str
    probabilidad_marcador: float = Field(ge=0.0, le=100.0)