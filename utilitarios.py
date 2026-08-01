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

def media(numeros: list[float]) -> float:
    """Calcular a média aritmética de uma lista de números.

    Args:
        numeros: lista de números a serem somados.

    Returns:
        A média dos números.

    Raises:
        ValueError: se a lista estiver vazia.
        TypeError: se algum item não for número (int ou float).

    Examples:
        >>> media([2, 4, 6])
        4.0
        >>> media([10])
        10.0
    """
    if not isinstance(numeros, list):
        raise TypeError("A entrada deve ser uma lista")
    if not numeros:
        raise ValueError("Lista vazia")
    for num in numeros:
        if not isinstance(num, (int, float)) or isinstance(num, bool):
            raise TypeError("A lista deve conter apenas números")
    return float(sum(numeros) / len(numeros))