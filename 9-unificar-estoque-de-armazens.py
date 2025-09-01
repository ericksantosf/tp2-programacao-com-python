from typing import List

def unificar_e_contar_estoque(
    produtos_a: List[str], 
    produtos_b: List[str], 
    produtos_c: List[str]
) -> None:
    """
    Unifica três listas de produtos em uma única lista de estoque total
    e conta a ocorrência de cada produto.

    Args:
        produtos_a (List[str]): Lista de produtos do armazém A.
        produtos_b (List[str]): Lista de produtos do armazém B.
        produtos_c (List[str]): Lista de produtos do armazém C.
    """
    estoque_total: List[str] = produtos_a + produtos_b + produtos_c
    print(f"Estoque total unificado: {estoque_total}")

    print("\nContagem de cada item no estoque:")
    itens_unicos: set[str] = set(estoque_total)
    
    for item in itens_unicos:
        quantidade: int = estoque_total.count(item)
        print(f"- {item}: {quantidade} unidades")

produtos_a: List[str] = ["banana", "maçã"]
produtos_b: List[str] = ["laranja", "pera"]
produtos_c: List[str] = ["laranja", "banana", "maçã", "romã"]

unificar_e_contar_estoque(produtos_a, produtos_b, produtos_c)