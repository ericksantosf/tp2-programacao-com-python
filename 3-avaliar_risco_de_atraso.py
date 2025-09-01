from typing import Literal

def avaliar_risco_de_atraso(
    distancia_km: int, 
    clima: Literal["chuva", "sol", "nublado"], 
    zona_entrega: Literal["rural", "urbana"]
) -> None:
    """
    Avalia o risco de atraso em uma entrega com base na distância, clima e zona.

    Args:
        distancia_km (int): A distância da entrega em quilômetros.
        clima (Literal["chuva", "sol", "nublado"]): A condição climática prevista.
        zona_entrega (Literal["rural", "urbana"]): A zona geográfica do destino.
    """
    print(f"Avaliando entrega (Distância: {distancia_km}km, Clima: {clima}, Zona: {zona_entrega})...")
    
    if (distancia_km > 300 and clima == "chuva") or zona_entrega == "rural":
        print("Risco alto de atraso")
    else:
        print("Entrega dentro do previsto")

# --- Exemplo de uso ---
distancia: int = 350
clima_previsto: Literal["chuva", "sol", "nublado"] = "chuva"
zona: Literal["rural", "urbana"] = "rural"

avaliar_risco_de_atraso(distancia, clima_previsto, zona)