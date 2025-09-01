def tratar_falhas_de_sensor(codigo_falha: str, temperatura: int) -> None:
    """
    Determina a ação a ser tomada com base no código de falha e na temperatura de um sensor.

    Args:
        codigo_falha (str): O código de erro registrado pelo sensor (ex: "F1", "F2").
        temperatura (int): A temperatura atual da linha de montagem.
    """
    print(f"Analisando Falha (Código: {codigo_falha}, Temperatura: {temperatura}°C)...")

    if codigo_falha == "F1" and temperatura < 40:
        print("Reiniciar máquina")
    elif codigo_falha == "F2" and temperatura > 60:
        print("Verificar conexão elétrica e sistema de refrigeração")
    elif codigo_falha == "F3" and 45 <= temperatura <= 55:
        print("Ajustar temperatura da esteira")
    elif codigo_falha == "F4":
        print("Realizar diagnóstico dos sensores ópticos")
    else:
        print("Falha não reconhecida pelo sistema de alarme. Acionar engenheiro responsável")

# --- Exemplo de uso ---
codigo: str = "F2"
temperatura_atual: int = 75

tratar_falhas_de_sensor(codigo, temperatura_atual)