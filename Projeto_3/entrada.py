
import config


def quantidade_valida(texto):
    try:
        quantidade = int(texto)
        return 1 <= quantidade <= config.MAX_PESSOAS

    except ValueError:
        return False


def pedir_quantidade():
    while True:
        texto = input("Quantas pessoas vão participar? ")

        if quantidade_valida(texto):
            return int(texto)

        print("Quantidade inválida! Tenta novamente.")


def formatar_data(data):
    meses = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    return f"{data.day} {meses[data.month - 1]}"
