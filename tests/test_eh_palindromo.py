import pytest

import utilitarios

pytestmark = pytest.mark.funcao("eh_palindromo")


def test_palindromo_com_espacos():
    assert utilitarios.eh_palindromo("Ame a ema") is True


def test_palindromo_frase_maior():
    assert utilitarios.eh_palindromo("Anotaram a data da maratona") is True


def test_ignora_pontuacao():
    assert utilitarios.eh_palindromo("Roma, me tem amor!") is True


def test_ignora_maiusculas():
    assert utilitarios.eh_palindromo("ArArA") is True


def test_digitos_tambem_valem():
    assert utilitarios.eh_palindromo("12321") is True


def test_nao_palindromo():
    assert utilitarios.eh_palindromo("python") is False


def test_texto_vazio_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.eh_palindromo("")


def test_somente_espacos_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.eh_palindromo("   ")


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.eh_palindromo(121)
