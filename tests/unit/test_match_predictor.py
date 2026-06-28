import pytest
from src.schemas.stats import FuerzaEquipo, PromediosLiga
from src.prediction.match_predictor import calcular_lambda

def test_calcular_lambda_basico():
    # Arrange: Ajustamos la defensa_local a 1.30 para el cálculo
    fuerza_local = FuerzaEquipo(ataque_local=1.40, defensa_local=1.30, ataque_visitante=1.0, defensa_visitante=1.0)
    fuerza_visitante = FuerzaEquipo(ataque_local=1.0, defensa_local=1.0, ataque_visitante=1.0, defensa_visitante=1.30)
    promedios = PromediosLiga(promedio_local=1.50, promedio_visitante=1.20)
    
    # Act
    l_local, l_visitante = calcular_lambda(fuerza_local, fuerza_visitante, promedios)
    
    # Assert
    assert round(l_local, 2) == 2.73 # 1.40 * 1.30 * 1.50
    assert round(l_visitante, 2) == 1.56 # 1.0 * 1.30 * 1.20