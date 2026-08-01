import pytest

import utilitarios


def pytest_addoption(parser):
    parser.addoption(
        "--exigir-implementacao",
        action="store_true",
        default=False,
        help="Não pula testes de funções ausentes: falha se a função não existir.",
    )


def pytest_collection_modifyitems(config, items):

    exigir = config.getoption("--exigir-implementacao")

    for item in items:
        marcador = item.get_closest_marker("funcao")
        if marcador is None:
            continue

        nome = marcador.args[0]
        existe = callable(getattr(utilitarios, nome, None))

        if not existe and not exigir:
            item.add_marker(
                pytest.mark.skip(
                    reason=f"`{nome}` ainda não foi implementada em utilitarios.py"
                )
            )