import random

from config import NUM_DIGITOS


def gerar_segredo():
    """
    Gera um número secreto com algarismos diferentes.
    Devolve o número como uma string.
    """
    algarismos = random.sample("0123456789", NUM_DIGITOS)
    segredo = "".join(algarismos)

    return segredo


def tentativa_valida(tentativa):
    """
    Verifica se a tentativa tem o número correto de algarismos,
    se contém apenas números e se não tem algarismos repetidos.
    """
    if not isinstance(tentativa, str):
        return False

    if len(tentativa) != NUM_DIGITOS:
        return False

    if not tentativa.isdigit():
        return False

    if len(set(tentativa)) != NUM_DIGITOS:
        return False

    return True
