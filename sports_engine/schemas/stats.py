from pydantic import BaseModel, Field

class PromediosLiga(BaseModel):
    promedio_local: float = Field(ge=0.0)
    promedio_visitante: float = Field(ge=0.0)

class FuerzaEquipo(BaseModel):
    ataque_local: float = Field(ge=0.0)
    defensa_local: float = Field(ge=0.0)
    ataque_visitante: float = Field(ge=0.0)
    defensa_visitante: float = Field(ge=0.0)