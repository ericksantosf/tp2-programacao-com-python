from typing import List

def otimizar_verificacao_sensores(temperaturas: List[int], limite: int) -> None:
    """
    Verifica uma lista de temperaturas de sensores e imprime um alerta para
    cada sensor que estiver acima de um limite especificado.

    Args:
        temperaturas (List[int]): A lista com as leituras de temperatura.
        limite (int): O valor de temperatura limite.
    """
    print(f"Verificando sensores contra o limite de {limite}°C...")
    
    for numero_sensor, temp in enumerate(temperaturas, start=1):
        if temp > limite:
            print(f"Sensor {numero_sensor} acima do limite (Temperatura: {temp}°C)")

leituras_sensores: List[int] = [28, 31, 27, 35, 29]
limite_temperatura: int = 30

otimizar_verificacao_sensores(leituras_sensores, limite_temperatura)