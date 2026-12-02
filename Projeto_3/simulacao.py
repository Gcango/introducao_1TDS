from aniversarios import gerar_aniversarios, encontrar_repetido
from config import INTERVALO_PROGRESSO


def probabilidade(sucessos, total):
    return round(sucessos / total * 100, 2)


def simular(n, vezes):
    sucessos = 0
    for i in range(vezes):
        if i % INTERVALO_PROGRESSO == 0:
            print(i, 'simulações feitas...')
        grupo = gerar_aniversarios(n)
        if encontrar_repetido(grupo) is not None:
            sucessos += 1
    return sucessos