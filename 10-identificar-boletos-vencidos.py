from typing import List

def verificar_situacao_boletos(boletos: List[str], data_atual: str) -> None:
    """
    Verifica uma lista de boletos, compara suas datas de vencimento com a data atual,
    e informa a situação de cada um, totalizando os vencidos.

    Args:
        boletos (List[str]): Uma lista com datas de vencimento no formato 'AAAA-MM-DD'.
        data_atual (str): A data de referência no formato 'AAAA-MM-DD'.
    """
    total_vencidos: int = 0
    
    for numero_boleto, data_vencimento in enumerate(boletos, 1):
        situacao: str
        if data_vencimento < data_atual:
            situacao = "vencido"
            total_vencidos += 1
        elif data_vencimento == data_atual:
            situacao = "vence hoje"
        else:
            situacao = "dentro do prazo"
        
        print(f"Boleto: {numero_boleto} | Vencimento: {data_vencimento} | Situação: {situacao}")

    print(f"\nTotal de boletos vencidos: {total_vencidos}")

data_atual: str = "2025-08-12"
boletos: List[str] = [
    "2025-08-05",  # vencido
    "2025-08-12",  # vence hoje
    "2025-08-15",  # ainda válido
    "2025-08-01"   # vencido
]

verificar_situacao_boletos(boletos, data_atual)