from typing import List

def simular_tentativas_de_conexao(resultados: List[bool], limite_tentativas: int) -> None:
    """
    Simula um processo de conexão, interrompendo se o limite de tentativas for atingido sem sucesso.

    Args:
        resultados (List[bool]): Uma lista de resultados de conexão (True para sucesso, False para falha).
        limite_tentativas (int): O número máximo de tentativas permitidas.
    """
    tentativas: int = 0
    sucesso: bool = False
    
    while tentativas < limite_tentativas:
        print("Tentando conectar...")
        if resultados[tentativas]:
            print("Conexão bem-sucedida!")
            sucesso = True
            break

        tentativas += 1

    if not sucesso:
        print("Conexão interrompida após limite de tentativas")

tentativas_conexao: List[bool] = [False, False, False, True, True]
limite: int = 4
simular_tentativas_de_conexao(tentativas_conexao, limite)