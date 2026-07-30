import pytest

import utilitarios

pytestmark = pytest.mark.funcao("contar_vogais")


def test_palavra_simples():
    assert utilitarios.contar_vogais("github") == 2


def test_conta_maiusculas():
    assert utilitarios.contar_vogais("AEIOU") == 5


def test_conta_vogais_acentuadas():
    assert utilitarios.contar_vogais("programação") == 5


def test_acentos_variados():
    assert utilitarios.contar_vogais("ÁÉÍÓÚâêôãõà") == 11


def test_sem_vogais_retorna_zero():
    assert utilitarios.contar_vogais("xyz") == 0


def test_texto_vazio_retorna_zero():
    assert utilitarios.contar_vogais("") == 0


def test_retorna_inteiro():
    assert isinstance(utilitarios.contar_vogais("teste"), int)


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.contar_vogais(None)
