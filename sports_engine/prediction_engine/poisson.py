import math
from typing import List, Dict, Tuple
from src.storage_engine.models.fixture import Partido # Importamos el modelo tipado

# 1. Promedios de la liga
def calcular_promedios_liga(partidos: List[Partido]) -> Dict[str, float]:
    """Calcula el promedio de goles anotados por locales y visitantes en la liga."""
    if not partidos:
        return {"promedio_local": 0.0, "promedio_visitante": 0.0}
        
    total_partidos = len(partidos)
    total_goles_local = sum(p.goles_local for p in partidos)
    total_goles_visitante = sum(p.goles_visitante for p in partidos)
    
    return {
        "promedio_local": total_goles_local / total_partidos,
        "promedio_visitante": total_goles_visitante / total_partidos
    }

# 2. Fuerza de los equipos
def calcular_fuerza_equipo(id_equipo: int, partidos: List[Partido], promedios_liga: Dict[str, float]) -> Dict[str, float]:
    """Calcula la fuerza ofensiva y defensiva de un equipo."""
    partidos_local = [p for p in partidos if p.id_equipo_local == id_equipo]
    partidos_visitante = [p for p in partidos if p.id_equipo_visitante == id_equipo]
    
    promedio_anotados_local = sum(p.goles_local for p in partidos_local) / len(partidos_local) if partidos_local else 0.0
    promedio_recibidos_local = sum(p.goles_visitante for p in partidos_local) / len(partidos_local) if partidos_local else 0.0
    
    promedio_anotados_visitante = sum(p.goles_visitante for p in partidos_visitante) / len(partidos_visitante) if partidos_visitante else 0.0
    promedio_recibidos_visitante = sum(p.goles_local for p in partidos_visitante) / len(partidos_visitante) if partidos_visitante else 0.0

    division_segura = lambda x, y: x / y if y > 0 else 1.0

    return {
        "ataque_local": division_segura(promedio_anotados_local, promedios_liga['promedio_local']),
        "defensa_local": division_segura(promedio_recibidos_local, promedios_liga['promedio_visitante']),
        "ataque_visitante": division_segura(promedio_anotados_visitante, promedios_liga['promedio_visitante']),
        "defensa_visitante": division_segura(promedio_recibidos_visitante, promedios_liga['promedio_local'])
    }

# 3. Goles Esperados (Lambda)
def goles_esperados(fuerza_local: Dict[str, float], fuerza_visitante: Dict[str, float], promedios_liga: Dict[str, float]) -> Tuple[float, float]:
    """Calcula el valor de lambda (λ)."""
    lambda_local = fuerza_local['ataque_local'] * fuerza_visitante['defensa_visitante'] * promedios_liga['promedio_local']
    lambda_visitante = fuerza_visitante['ataque_visitante'] * fuerza_local['defensa_local'] * promedios_liga['promedio_visitante']
    
    return lambda_local, lambda_visitante

# 4. Probabilidad de Poisson (Con Validación)
def probabilidad_poisson(goles: int, goles_esperados_lambda: float) -> float:
    """Calcula P(k) dado un λ. Lanza excepciones si los valores son inválidos."""
    if goles < 0:
        raise ValueError("Los goles no pueden ser negativos.")
    if goles_esperados_lambda < 0:
        raise ValueError("El valor de lambda (goles esperados) no puede ser negativo.")
        
    return (math.exp(-goles_esperados_lambda) * math.pow(goles_esperados_lambda, goles)) / math.factorial(goles)

# 5. Matriz de Probabilidades (Optimizada)
def matriz_probabilidad_partido(lambda_local: float, lambda_visitante: float, max_goles: int = 10) -> List[List[float]]:
    """Genera la matriz precalculando los vectores de probabilidad para máxima eficiencia."""
    # Precalcular las listas (O(N) en lugar de O(N^2))
    prob_local = [probabilidad_poisson(i, lambda_local) for i in range(max_goles + 1)]
    prob_visitante = [probabilidad_poisson(i, lambda_visitante) for i in range(max_goles + 1)]
    
    # Construir la matriz multiplicando los vectores precalculados
    matriz = []
    for i in range(max_goles + 1):
        fila = [prob_local[i] * prob_visitante[j] for j in range(max_goles + 1)]
        matriz.append(fila)
        
    return matriz

# 6. Resultados 1X2
def resultados_partido(matriz: List[List[float]]) -> Dict[str, float]:
    """Calcula 1X2 sumando la matriz. Usar max_goles=10 acerca la suma total a ~1.0"""
    victoria_local = 0.0
    empate = 0.0
    victoria_visitante = 0.0
    
    max_prob = 0.0
    marcador_mas_probable = "0-0"
    
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            prob = matriz[i][j]
            
            if i > j:
                victoria_local += prob
            elif i == j:
                empate += prob
            else:
                victoria_visitante += prob
                
            if prob > max_prob:
                max_prob = prob
                marcador_mas_probable = f"{i}-{j}"
                
    return {
        "victoria_local": round(victoria_local * 100, 2),
        "empate": round(empate * 100, 2),
        "victoria_visitante": round(victoria_visitante * 100, 2),
        "marcador_mas_probable": marcador_mas_probable
    }