import pytest

import utilitarios

pytestmark = pytest.mark.funcao("eh_primo")


def test_dois_e_primo():
    assert utilitarios.eh_primo(2) is True


def test_primos_pequenos():
    assert utilitarios.eh_primo(3) is True
    assert utilitarios.eh_primo(7) is True


def test_primo_maior():
    assert utilitarios.eh_primo(97) is True


def test_composto():
    assert utilitarios.eh_primo(9) is False


def test_zero_e_um_nao_sao_primos():
    assert utilitarios.eh_primo(0) is False
    assert utilitarios.eh_primo(1) is False


def test_negativo_nao_e_primo_e_nao_levanta_erro():
    assert utilitarios.eh_primo(-7) is False


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.eh_primo(7.0)
