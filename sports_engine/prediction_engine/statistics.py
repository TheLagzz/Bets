from typing import List
from src.storage_engine.models.fixture import Partido
from src.schemas.stats import PromediosLiga, FuerzaEquipo

def calcular_promedios_liga(partidos: List[Partido]) -> PromediosLiga:
    """Calcula promedios de la liga y retorna un esquema validado."""
    if not partidos:
        return PromediosLiga(promedio_local=0.0, promedio_visitante=0.0)
        
    total_partidos = len(partidos)
    total_goles_local = sum(p.goles_local for p in partidos)
    total_goles_visitante = sum(p.goles_visitante for p in partidos)
    
    return PromediosLiga(
        promedio_local=total_goles_local / total_partidos,
        promedio_visitante=total_goles_visitante / total_partidos
    )

def calcular_fuerza_equipo(id_equipo: int, partidos: List[Partido], promedios_liga: PromediosLiga) -> FuerzaEquipo:
    """Calcula la fuerza ofensiva y defensiva retornando un esquema estricto."""
    partidos_local = [p for p in partidos if p.id_equipo_local == id_equipo]
    partidos_visitante = [p for p in partidos if p.id_equipo_visitante == id_equipo]
    
    promedio_anotados_local = sum(p.goles_local for p in partidos_local) / len(partidos_local) if partidos_local else 0.0
    promedio_recibidos_local = sum(p.goles_visitante for p in partidos_local) / len(partidos_local) if partidos_local else 0.0
    
    promedio_anotados_visitante = sum(p.goles_visitante for p in partidos_visitante) / len(partidos_visitante) if partidos_visitante else 0.0
    promedio_recibidos_visitante = sum(p.goles_local for p in partidos_visitante) / len(partidos_visitante) if partidos_visitante else 0.0

    division_segura = lambda x, y: x / y if y > 0 else 1.0

    return FuerzaEquipo(
        ataque_local=division_segura(promedio_anotados_local, promedios_liga.promedio_local),
        defensa_local=division_segura(promedio_recibidos_local, promedios_liga.promedio_visitante),
        ataque_visitante=division_segura(promedio_anotados_visitante, promedios_liga.promedio_visitante),
        defensa_visitante=division_segura(promedio_recibidos_visitante, promedios_liga.promedio_local)
    )