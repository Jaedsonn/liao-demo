import pytest

import utilitarios

pytestmark = pytest.mark.funcao("fatorial")


def test_fatorial_de_cinco():
    assert utilitarios.fatorial(5) == 120


def test_fatorial_de_zero_e_um():
    assert utilitarios.fatorial(0) == 1


def test_fatorial_de_um():
    assert utilitarios.fatorial(1) == 1


def test_numero_maior():
    assert utilitarios.fatorial(10) == 3628800


def test_retorna_inteiro():
    assert isinstance(utilitarios.fatorial(4), int)


def test_negativo_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.fatorial(-1)


def test_float_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.fatorial(3.0)


def test_bool_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.fatorial(True)


def test_string_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.fatorial("5")
