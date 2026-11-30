import random

pontos_user = 0
pontos_comp = 0

opcao = ['r', 't', 'p']

while True:
    escolha_user = input("Escola R(Pedra)"
                         "/T(Tesoura)"
                         "/P(Papel)"
                         "/Q(Para Sair): ").lower()
    if escolha_user == 'q':
        break
    if escolha_user not in opcao:
        continue


    escolha_comp = random.randint(0, 2)
    # 0: R, 1: T, 2: P
    opcao_comp = opcao[escolha_comp]

    if escolha_user == opcao_comp:
        print("Empate!")

    elif escolha_user == 'r' and opcao_comp == 't':
        print(f"Você ganhou!")
        pontos_user = pontos_user + 1

    elif escolha_user == 'p' and opcao_comp == 'r':
        print("Você ganhou!")
        pontos_user = pontos_user + 1

    elif escolha_user == 't' and opcao_comp == 'p':
        print("Você ganhou!")
        pontos_user = pontos_user + 1
    else:
        print("Você Perdeu")
        pontos_comp = pontos_comp + 1

print(f"Sua Pontuação {pontos_user} ")
print(f"Pontuação do computador {pontos_comp}")

if pontos_comp > pontos_user:
    print("Derrota!!!")
elif pontos_comp == escolha_user:
    print("Empate")
else:
    print("Vitoria!!")

    print("Goddbay!!!")

<<<<<<< HEAD
""" O programa importa a biblioteca random, para o computador conseguir escolher aleatoriamente. Além disso, o prgrama cria duas pontuações, uma para o utilizador e outra para o computador, ambas iniciadas em 0. Ele cria uma lista com 3 opções de jogo: Pedra (r), Tesoura (t) e Papel (p) e para sair do jogo (q)"""
=======

<<<<<<< HEAD
#Exercicio 15
#o jogo e pedra, papel e tesoura

#Este programa permete ao jogador que é utilizador escolher entre pedra, papel ou tesoura
#o computador tambem escolhe entre pedra, papel ou tesoura o computador faz um papel aleatorio
#e no final o programa compara as duas escolhas feitas pelo jogador e o computador
#pra saber quem ganhou o programa faz assim
#se o jogadro colocasse pedra e o computador colocar tesoura o jogador ganha
#se o jogador colocasse papel e o computador colocar tesoura o jogador perde
#se o jogador colocasse tesoura e o computador colocar pedra o jogador perde
=======






"""Neste exercício, entendi como funciona o jogo Pedra, Papel e Tesoura em Python.
 Aprendi que podemos usar o random.randint() para o computador escolher uma opção 
aleatória, e utilizar as condições if, elif e else para verificar quem ganhou ou perdeu.
 Também percebi como adicionar pontos ao jogador e ao computador e, no final,
 comparar as pontuações para descobrir quem venceu o jogo."""




>>>>>>> 1a8b33e (Coemntário sobre o exercício 15)
>>>>>>> f7186d44f06d1f2cddec02960dc7ff425270ee6a
