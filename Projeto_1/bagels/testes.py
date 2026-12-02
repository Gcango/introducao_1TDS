from pistas import obter_pistas

assert obter_pistas('248', '248') == 'Acertaste!'
assert obter_pistas('843', '248') == 'Fermi Pico'
assert obter_pistas('159', '248') == 'Bagels'
assert obter_pistas('482', '248') == 'Pico Pico Pico'
assert obter_pistas('208', '248') == 'Fermi Fermi'
assert obter_pistas('428', '248') == 'Fermi Pico Pico'

print('Todos os testes passaram!')