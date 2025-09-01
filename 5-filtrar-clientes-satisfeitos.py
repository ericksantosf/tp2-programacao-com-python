from typing import List

def filtrar_clientes_satisfeitos(notas: List[int]) -> None:
    """
    Percorre uma lista de notas de avaliação e imprime apenas aquelas
    que são consideradas de clientes satisfeitos (nota > 7).

    Args:
        notas (List[int]): Uma lista contendo as notas de avaliação.
    """
    print("Notas de clientes satisfeitos:")
    for nota in notas:
        if nota > 7:
            print(nota)

notas_avaliacao: List[int] = [5, 8, 10, 6, 9, 4]
filtrar_clientes_satisfeitos(notas_avaliacao)