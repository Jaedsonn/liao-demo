import pytest

import utilitarios

pytestmark = pytest.mark.funcao("saudacao")


def test_caso_normal():
    assert utilitarios.saudacao("Ana") == "Olá, Ana!"


def test_remove_espacos_das_pontas():
    assert utilitarios.saudacao("  Jaedson  ") == "Olá, Jaedson!"


def test_nome_vazio_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.saudacao("   ")


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.saudacao(42)
