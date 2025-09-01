from typing import List

def gerar_lista_comissoes(valor_maximo: int, passo: int) -> List[int]:
    """
    Cria uma lista de valores numéricos em um intervalo com um passo definido.

    Args:
        valor_maximo (int): O valor máximo a ser incluído na lista.
        passo (int): O incremento entre cada valor da lista.

    Returns:
        List[int]: A lista de comissões gerada.
    """
    return list(range(0, valor_maximo + 1, passo))

comissoes: List[int] = gerar_lista_comissoes(valor_maximo=50, passo=5)
print(f"Lista de comissões: {comissoes}")