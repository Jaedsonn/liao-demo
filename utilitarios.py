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