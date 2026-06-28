from typing import Tuple
from src.schemas.stats import FuerzaEquipo, PromediosLiga
from src.schemas.prediction import MatrizProbabilidad, Resultado1X2
from src.prediction.poisson import probabilidad_poisson

def calcular_lambda(fuerza_local: FuerzaEquipo, fuerza_visitante: FuerzaEquipo, promedios_liga: PromediosLiga) -> Tuple[float, float]:
    """Calcula goles esperados usando los atributos validados de Pydantic."""
    lambda_local = fuerza_local.ataque_local * fuerza_visitante.defensa_visitante * promedios_liga.promedio_local
    lambda_visitante = fuerza_visitante.ataque_visitante * fuerza_local.defensa_local * promedios_liga.promedio_visitante
    
    return lambda_local, lambda_visitante

def crear_matriz(lambda_local: float, lambda_visitante: float, max_goles: int = 10) -> MatrizProbabilidad:
    """Construye la matriz de distribución y la encapsula en un DTO."""
    prob_local = [probabilidad_poisson(i, lambda_local) for i in range(max_goles + 1)]
    prob_visitante = [probabilidad_poisson(i, lambda_visitante) for i in range(max_goles + 1)]
    
    matriz = []
    for i in range(max_goles + 1):
        fila = [prob_local[i] * prob_visitante[j] for j in range(max_goles + 1)]
        matriz.append(fila)
        
    return MatrizProbabilidad(matriz=matriz, max_goles=max_goles)

def resultado_1x2(matriz_prob: MatrizProbabilidad) -> Resultado1X2:
    """Lee la matriz probabilística y la transforma en mercados de apuestas."""
    victoria_local = 0.0
    empate = 0.0
    victoria_visitante = 0.0
    
    max_prob = 0.0
    marcador_mas_probable = "0-0"
    probabilidad_marcador = 0.0
    
    matriz = matriz_prob.matriz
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
                probabilidad_marcador = prob
                
    return Resultado1X2(
        victoria_local=round(victoria_local * 100, 2),
        empate=round(empate * 100, 2),
        victoria_visitante=round(victoria_visitante * 100, 2),
        marcador_mas_probable=marcador_mas_probable,
        probabilidad_marcador=round(probabilidad_marcador * 100, 2)
    )