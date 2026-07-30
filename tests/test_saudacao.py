"""Teste de referência — Grupo 00 (exemplo).

Copie este arquivo como modelo para o teste do seu grupo.
Nome do arquivo: tests/test_<nome_da_funcao>.py
"""

import pytest

from utilitarios import saudacao


def test_saudacao_simples():
    assert saudacao("Ana") == "Olá, Ana!"


def test_saudacao_remove_espacos():
    assert saudacao("  Jaedson  ") == "Olá, Jaedson!"


def test_saudacao_vazia_levanta_erro():
    with pytest.raises(ValueError):
        saudacao("   ")


def test_saudacao_tipo_errado_levanta_erro():
    with pytest.raises(TypeError):
        saudacao(42)
