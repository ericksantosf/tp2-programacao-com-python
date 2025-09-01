from typing import List

def reorganizar_fila_de_pedidos(
    pedidos: List[str], 
    pedido_urgente: str, 
    prioridade_urgente: bool, 
    pedido_a_substituir: str
) -> List[str]:
    """
    Reorganiza uma lista de pedidos com base em um critério de urgência.

    - Se a prioridade for urgente, insere o novo pedido no início da fila.
    - Caso contrário, substitui um pedido existente pelo novo.

    Args:
        pedidos (List[str]): A lista atual de pedidos.
        pedido_urgente (str): O novo pedido a ser processado.
        prioridade_urgente (bool): True se o pedido for urgente, False caso contrário.
        pedido_a_substituir (str): O pedido a ser substituído em caso de não urgência.

    Returns:
        List[str]: A lista de pedidos atualizada.
    """
    fila_modificada: List[str] = pedidos.copy()

    if prioridade_urgente:
        fila_modificada.insert(0, pedido_urgente)
    else:
        if pedido_a_substituir in fila_modificada:
            indice: int = fila_modificada.index(pedido_a_substituir)
            fila_modificada[indice] = pedido_urgente
        else:
            print(f"Explicação (Cenário C): Pedido '{pedido_a_substituir}' não encontrado para substituição.")
            
    return fila_modificada

# Cenário A (urgente)
pedidos_a: List[str] = ["P123", "P456", "P789"]
fila_final_a: List[str] = reorganizar_fila_de_pedidos(pedidos_a, "P999", True, "P456")
print(f"Fila final (Cenário A): {fila_final_a}\n")

# Cenário B (não urgente + substituição existe)
pedidos_b: List[str] = ["P123", "P456", "P789"]
fila_final_b: List[str] = reorganizar_fila_de_pedidos(pedidos_b, "P999", False, "P456")
print(f"Fila final (Cenário B): {fila_final_b}\n")

# Cenário C (não urgente + substituição não existe)
pedidos_c: List[str] = ["P123", "P456", "P789"]
fila_final_c: List[str] = reorganizar_fila_de_pedidos(pedidos_c, "P999", False, "P000")
print(f"Fila final (Cenário C): {fila_final_c}\n")