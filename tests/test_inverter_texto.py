import pytest

import utilitarios

pytestmark = pytest.mark.funcao("inverter_texto")


def test_palavra_simples():
    assert utilitarios.inverter_texto("Git") == "tiG"


def test_frase_com_espacos():
    assert utilitarios.inverter_texto("ola mundo") == "odnum alo"


def test_preserva_acentos():
    assert utilitarios.inverter_texto("ação") == "oãça"


def test_texto_vazio_retorna_vazio():
    assert utilitarios.inverter_texto("") == ""


def test_inverter_duas_vezes_volta_ao_original():
    original = "controle de versao"
    assert utilitarios.inverter_texto(utilitarios.inverter_texto(original)) == original


def test_retorna_string():
    assert isinstance(utilitarios.inverter_texto("abc"), str)


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.inverter_texto(123)
