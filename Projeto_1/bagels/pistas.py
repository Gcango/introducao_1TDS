def obter_pistas(tentativa, segredo):
    if tentativa == segredo:
        return 'Acertaste!'

    pistas = []

    for i in range(len(tentativa)):
        if tentativa[i] == segredo[i]:
            pistas.append('Fermi')
        elif tentativa[i] in segredo:
            pistas.append('Pico')

    if not pistas:
        return 'Bagels'

    pistas.sort()

    return ' '.join(pistas)