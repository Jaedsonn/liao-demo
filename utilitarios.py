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

def contar_vogais(texto: str) -> int:
    """Conta quantas vogais existem em um texto.

    Considera vogais maiúsculas, minúsculas e acentuadas.

    Args:
        texto: texto a ser analisado.

    Returns:
        A quantidade de vogais encontradas em `texto`.

    Raises:
        TypeError: se `texto` não for uma string.

    Examples:
        >>> contar_vogais("programação")
        5
        >>> contar_vogais("xyz")
        0
    """
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    vogais = set("aeiouáéíóúàâãêôõüAEIOUÁÉÍÓÚÀÂÃÊÔÕÜ")
    return sum(1 for letra in texto if letra in vogais)