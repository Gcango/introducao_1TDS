import random

print("Seja Bem vindo")
escol_num = input("Digite um numero tetco do desafio:")

if escol_num.isdigit():
    escol_num = int(escol_num)
else:
    print("Erro: valor informado não é numerico. Execute novamente")
    quit()
random_num = random.randint(0, escol_num)

n_choice = 0

while True:
    resp_user = input("Advinha o numero: ")

    if resp_user.isdigit():
        resp_user = int(resp_user)
    else:
        print("Erro: valor informado não é numerico")
        continue
    n_choice = n_choice + 1
    if resp_user == random_num:
        print("Acertou!")
        break
    elif resp_user > random_num:
        print("Chutou alto, numeor randomico é menor que isso...")
    else:
        print("Chutou baixo, o numero é maior que isso..")

print(f"Nº de tentativas: {n_choice}")


