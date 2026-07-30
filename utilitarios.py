"""
Kit de Utilidades — arquivo principal do projeto.

Este é o arquivo que TODOS os grupos editam. Cada grupo implementa
exatamente UMA função, a que está descrita na issue do seu grupo.

REGRAS
------
1. Implemente apenas a função da SUA issue.
2. Adicione a função no fim do arquivo, logo acima do marcador
   `# === FIM DAS FUNÇÕES ===`.
3. NUNCA altere, renomeie ou apague a função de outro grupo.
4. Toda função precisa de: type hints, docstring com exemplos
   (formato doctest) e um arquivo de teste em `tests/`.
5. Mantenha as funções em ordem alfabética? Não. Só anexe no fim.
   Isso reduz a chance de conflito com outros grupos.
"""


def saudacao(nome: str) -> str:
    """Monta uma saudação para a pessoa informada.

    Esta função é o EXEMPLO de referência. Use-a como modelo de
    assinatura, docstring, validação e estilo.

    Args:
        nome: nome da pessoa a ser saudada.

    Returns:
        A saudação já formatada.

    Raises:
        ValueError: se `nome` for vazio ou só espaços.

    Examples:
        >>> saudacao("Ana")
        'Olá, Ana!'
        >>> saudacao("  Jaedson  ")
        'Olá, Jaedson!'
    """
    if not isinstance(nome, str):
        raise TypeError("nome deve ser uma string")
    if not nome.strip():
        raise ValueError("nome não pode ser vazio")
    return f"Olá, {nome.strip()}!"


# === FIM DAS FUNÇÕES ===
