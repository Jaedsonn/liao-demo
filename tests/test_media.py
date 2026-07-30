import pytest

import utilitarios

pytestmark = pytest.mark.funcao("media")


def test_media_de_inteiros():
    assert utilitarios.media([2, 4, 6]) == pytest.approx(4.0)


def test_media_de_um_elemento():
    assert utilitarios.media([10]) == pytest.approx(10.0)


def test_media_com_floats():
    assert utilitarios.media([1.5, 2.5]) == pytest.approx(2.0)


def test_media_nao_arredondada():
    assert utilitarios.media([1, 2]) == pytest.approx(1.5)


def test_media_com_negativos():
    assert utilitarios.media([-2, 2]) == pytest.approx(0.0)


def test_retorna_float_mesmo_com_inteiros():
    assert isinstance(utilitarios.media([2, 4]), float)


def test_lista_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        utilitarios.media([])


def test_item_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.media([1, "2", 3])
