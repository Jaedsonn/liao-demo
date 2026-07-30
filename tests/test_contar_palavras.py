import pytest

import utilitarios

pytestmark = pytest.mark.funcao("contar_palavras")


def test_frase_simples():
    assert utilitarios.contar_palavras("git é muito legal") == 4


def test_uma_palavra():
    assert utilitarios.contar_palavras("python") == 1


def test_ignora_espacos_extras():
    assert utilitarios.contar_palavras("  git    e     github  ") == 3


def test_quebra_de_linha_e_tab_separam_palavras():
    assert utilitarios.contar_palavras("git\ne\tgithub") == 3


def test_texto_vazio_retorna_zero():
    assert utilitarios.contar_palavras("") == 0


def test_somente_espacos_retorna_zero():
    assert utilitarios.contar_palavras("   ") == 0


def test_retorna_inteiro():
    assert isinstance(utilitarios.contar_palavras("uma frase"), int)


def test_tipo_errado_levanta_type_error():
    with pytest.raises(TypeError):
        utilitarios.contar_palavras(["git", "github"])
