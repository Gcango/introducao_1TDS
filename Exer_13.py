print("Seja muito bem vindo ao quiz do Iury!")
resp_user = input("Quer começar? [S/N]:")

if resp_user != 'S':
    quit()

pontos = 0

print("Quem desenvolveu jogo Grand Theft Auto (GTA)?")
print("-" * 30)
print(" A) - Rockstar Games")
print(" C) - Ubisoft")
print(" C) - Activision")
print(" D) - EA")
print("-" * 30)

resp1 = input('Resposta:')
if resp1 == 'A':
    print('Correcta!')
    pontos = pontos + 1
else:
    print("Incorrecta!")

print("Quem foi o maior ditado de Angola?")
print("-" * 30)
print(" A) - Agostinho Neto")
print(" C) - Lucio Lara")
print(" C) - Savimbe")
print(" D) - Zé-Du")
print("-" * 30)

resp1 = input('Resposta:')
if resp1 == 'D':
    print('Correcta!')
    pontos = pontos + 1
else:
    print("Incorrecta!")

print(f"No total a sua pontução de {pontos}/2")
