"""
#40Conferedação de Nataçãp

from datetime import date
ano_actual = date.today().year

ano_nasc = int(input("insira o seu Ano de Nascimento:"))

idade = ano_actual - ano_nasc

if idade <= 9:
    print(f"O atleta tem {idade} anos.")
    print(f"Classificação: MIRIM")
elif idade <= 14:
    print(f"O atleta tem {idade} anos.")
    print(f"Classificação: INFANTIL")
elif idade <= 19:
    print(f"O atleta tem {idade} anos.")
    print(f"Classificação: JUNIOR")
elif idade <= 25:
    print(f"O atleta tem {idade} anos.")
    print(f"Classificação: SENIOR")
else:
    print(f"O atleta tem {idade} anos.")
    print(f"Classificação: Master")


#42 - retas que formam um triangulo
print("-="*30)
print("Analisador de Triangulo")
print("-="*30)

reta1 = float(input("Insira o valor da primeira reta:"))
reta2 = float(input("Insira o valor da segunda reta:"))
reta3 = float(input("insira o valor da terceira reta:"))

if reta1 + reta2 > reta3 and reta1 + reta3 > reta2 and reta3 + reta2 > reta1:
    print(f" Os pontos ({reta1}, {reta2}, {reta3}) PODEM FORMAR UM TRIANGULO ", end='')
    if reta1 == reta2 == reta3:
        print("Equilátero")
    elif reta1 != reta2 != reta3 != reta1:
        print("Escaleno")
    else:
        print("Isósceles")
else:
    print(f" Os pontos ({reta1}, {reta2}; {reta3}) NÃO FORMAM UM TRIANGULO")



#43 - Calculo do IMC

altura = float(input("Insira a sua Altura: "))
peso = float(input("Insira o seu Peso: "))
imc = peso /(altura ** 2)

print(f"O seu IMC = {imc: .1f}")
if imc < 18.5:
    print(f"Você esta com PESO BAIXO")
elif imc >= 18.5 and imc < 25:
    print(f"Você esta com PESO IDEAL")
elif imc >= 25 and imc < 30:
    print(f"Você esta com SOBREPESO")
elif imc >= 30 and imc < 40:
    print(f"Você esta com OBESIDADE")
else:
    print(f"Você esta com OBESIDADE MÓRBIDA")


#44 - Pagamento por Parcelas

preco = int(input(" Preço das Compras AKZ: "))
print("FORMAS DE PAGAMENTO")
print("[1] à vista dinheiro/cheque")
print("[2] à vista cartão")
print("[3] 2x no cartão ")
print("[4] 3x ou mais no cartão ")
opcao = int(input(" A Sua opção é:  "))
if opcao == 1:
    total_pagar = preco - (preco * 10 / 100)
    print(f"O Preço das tuas compras é {preco}, e o total com 10% de desconto {total_pagar: .2f} ")
elif opcao == 2:
    total_pagar = preco - (preco * 5 / 100) #para percentagem
    print(f"O Preço das tuas compras é {preco}, e o total com 5% de desconto é {total_pagar: .2f} ")
elif opcao == 3:
    total_pagar = preco
    parcela = total_pagar / 2
    print(f" Sua compra será parcelada em 2x de {parcela}")
    print(f"O valor a pagar pelas tuas compras é de {preco}")
elif opcao == 4:
    total_pagar = preco + (preco * 20 / 100)
    total_parc = int(input("Quantas parcelas? "))
    parcela = total_pagar / total_parc
    print(f" Sua compra será parcelada em  {total_parc}x com juros de {parcela} ")
    print(f"O Preço das tuas compras é {preco}, e o total a pagar é {total_pagar: .2f}")
else:
    print("Por favor escolhas as opções Correctas")




#45 - Janken-Pon - pedra papel tesoura

from random import randint
print("[1] - Papel")
print("[2] - Tesoura")
print("[3] - Pedra")

user = int(input("Escolha uma opção de JOGO: "))
pc = randint(1, 3)
print(f"Escolha do Computador foi {pc} ")

if user == 1 and pc == 3 or user == 2 and pc == 1 or user == 3 and pc == 2:
    print("Viva!!! Você Ganhou do Computador")
elif pc == 1 and user == 2 or pc == 2 and user == 1 or pc == 3 and user ==2:
    print("Opa... Computador ganhou de Voce")
else:
    print("O jogo Empatou")


#Resolução Certa

from random import randint
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0, 2)
print('''Sua opções: [0] Pedra
[1] Papel
[2] Tesoura''')
jogador = int(input("Qual é a sua Jogada? "))
print("computador jogou {}" .format(itens[computador]))
print("Jogador jogou {} ". format (itens[jogador]))
print("****")

if computador == 0:
    if jogador == 0:
        print("EMPATE")
    elif jogador == 1:
        print("JOGADOR VENCE")
    elif jogador == 2:
        print("COMPUTADOR VENCE")
    else:
        print("OPÇAO INVÁLIDA")
elif computador == 1:
    if jogador == 0:
        print("COMPUTADOR GANHOU")
    elif jogador == 1:
        print("EMPATE")
    elif jogador == 2:
        print("JOGADOR GANHOU")
    else:
        print("JOGADA INVÁLIDA")
elif computador == 2:
    if jogador == 0:
        print("JOGADOR GANHOU")
    elif jogador == 1:
        print("COMPUTADOR GANHOU")
    elif jogador == 2:
        print("EMPATE")
    else:print("JOGADA INVÁLIDA")




#46_Contagem Regressiva
from time import sleep


for cont in range(10, -1, -1):
    print(cont)
    sleep(0.5)
print("BUM!!! BUM!!! BUM!!!")



#47_Contagem Numeros Pares de 02 a 50


for cont in range(2, 51, 2):
    print(cont, end=" ")

print("ACABOU!!!")



#48_Soma dos numeros ímpares de 1 a 500

soma = 0
cont = 0
for num in range(1, 501, 2):
    if num % 3 == 0:
        soma = soma + num
        cont = cont + 1
print(f"A soma de todos os {cont} valores solicitados é {soma}")



#49_Tabuada de um número qualquer

num = int(input("insira um numero:"))
for cont in range(1, 11):
    print(f"{num} x {cont:2} = {num*cont}")

"""

#50_Soma de seis numeros pares digitados
soma = 0
cont = 0
for x in range(1, 7):
    num = int(input("insira um numero:"))
    if num % 2 == 0:
        soma = soma + num
        cont = cont + 1
print(f"Voce inseriu {cont} numeros pares e a soma foi {soma} ")
