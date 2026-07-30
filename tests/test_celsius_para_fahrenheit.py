import pytest

import utilitarios

pytestmark = pytest.mark.funcao("celsius_para_fahrenheit")


def test_congelamento_da_agua():
    assert utilitarios.celsius_para_fahrenheit(0) == pytest.approx(32.0)


def test_fervura_da_agua():
    assert utilitarios.celsius_para_fahrenheit(100) == pytest.approx(212.0)


def test_valor_negativo():
    assert utilitarios.celsius_para_fahrenheit(-40) == pytest.approx(-40.0)


def test_valor_quebrado():
    assert utilitarios.celsius_para_fahrenheit(37.5) == pytest.approx(99.5)


def test_zero_absoluto_e_valido():
    assert utilitarios.celsius_para_fahrenheit(-273.15) == pytest.approx(-459.67)


def test_retorna_float():
    assert isinstance(utilitarios.celsius_para_fahrenheit(0), float)


def test_abaixo_do_zero_absoluto_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.celsius_para_fahrenheit(-300)


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.celsius_para_fahrenheit("25")
