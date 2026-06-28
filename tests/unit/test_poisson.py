import pytest
from src.prediction.poisson import probabilidad_poisson

def test_probabilidad_poisson_cero_goles():
    # Arrange
    goles = 0
    esperados = 0.0
    
    # Act
    probabilidad = probabilidad_poisson(goles, esperados)
    
    # Assert
    assert probabilidad == 1.0 # Si se esperan 0 goles, la prob de 0 es 100%

def test_probabilidad_poisson_valores_normales():
    # Calculado teóricamente: P(2; 2.5) ≈ 0.2565
    prob = probabilidad_poisson(2, 2.5)
    assert 0.256 < prob < 0.257

def test_probabilidad_poisson_goles_negativos():
    with pytest.raises(ValueError, match="Los goles no pueden ser negativos"):
        probabilidad_poisson(-1, 2.0)

def test_probabilidad_poisson_lambda_negativo():
    with pytest.raises(ValueError, match="El valor de lambda.*no puede ser negativo"):
        probabilidad_poisson(2, -1.5)