def decodificar_mensagem(mensagem_cifrada: str) -> str:
    """
    Decodifica uma mensagem usando a Cifra de César. A chave é determinada
    pela contagem das letras 'D', 'd' e 'W' no texto cifrado.

    Args:
        mensagem_cifrada (str): O texto a ser decodificado.

    Returns:
        str: A mensagem decodificada.
    """
    chave: int = mensagem_cifrada.count('D') + mensagem_cifrada.count('d') + mensagem_cifrada.count('W')
    
    mensagem_real: str = ""
    alfabeto_len: int = 26

    for char in mensagem_cifrada:
        if 'a' <= char.lower() <= 'z':
            base: int = ord('a') if char.islower() else ord('A')
            novo_ord: int = ord(char) - chave
            if novo_ord < base:
                novo_ord += alfabeto_len
            mensagem_real += chr(novo_ord)
        else:
            mensagem_real += char
            
    return mensagem_real

mensagem_cifrada: str = "SbwKrQ eh phokRu q MDydvfulsW"
mensagem_decodificada: str = decodificar_mensagem(mensagem_cifrada)

print(f"Mensagem Cifrada: {mensagem_cifrada}")
print(f"Mensagem Real: {mensagem_decodificada}")