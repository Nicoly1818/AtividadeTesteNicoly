import pytest
from eficiencia_motor import calcular_eficiencia, classificar_eficiencia, analise_motor

def test_calculo_eficiencia_90_porcento():
    assert calcular_eficiencia(900, 1000) == 90.0

def test_calculo_eficiencia_855_porcento():
    assert calcular_eficiencia(855, 1000) == 85.5

def test_calculo_eficiencia_potencia_entrada_zero():
    with pytest.raises(ValueError):
        calcular_eficiencia(900, 0)

def test_classificacao_ie1_baixa():
    assert classificar_eficiencia(75.0) == "IE1 - Baixa eficiência"

def test_classificacao_ie2_media():
    assert classificar_eficiencia(85.0) == "IE2 - Eficiência média"

def test_classificacao_ie3_alta():
    assert classificar_eficiencia(92.0) == "IE3 - Alta eficiência"

def test_analise_motor_integra_resultados():
    resultado = analise_motor(880, 1000)
    assert resultado["eficiencia"] == 88.0
    assert resultado["classificacao"] == "IE2 - Eficiência média"
