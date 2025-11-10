from imc import calcular_imc, classificar_imc
import pytest

def test_calcular_imc():
    assert calcular_imc(70, 1.75) == 22.86

def test_classificar_imc():
    assert classificar_imc(17.9) == "abaixo do peso"
    assert classificar_imc(22.0) == "peso normal"
    assert classificar_imc(27.3) == "SOBREPESO"
    assert classificar_imc(33.0) == "OBESIDADE GRAU I"
    assert classificar_imc(37.0) == "OBESIDADE GRAU II"
    assert classificar_imc(45.0) == "Obesidade grau III"

def test_arredondamento_duas_casas():
    resultado = calcular_imc(63, 1.68) 
    assert resultado == 22.32

def test_altura_zero_gera_erro():
    with pytest.raises(ValueError, match="Altura deve ser maior que zero"):
        calcular_imc(70, 0)
