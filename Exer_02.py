"""
11#Calcular area e quantidade de tinta pintar uma parede

largura = float(input("Largura da parede: "))
altura = float(input("Altura da parede: "))

area = largura * altura
qtdade_tinta = area / 2

print(f"A sua parede tem a dimensão de {largura}x{altura} e a sua área é de {area}m2")
print(f"Para pintar essa parede você precisa de {qtdade_tinta}l de tinta")

12#Calcular o novo preço de um produto com desconto de 5%

preco = float(input("Qual é o preço do Produto: "))
cinco = (preco * 5) / 100
novo_preco = preco - cinco
print(f"O produto custa Akz{preco}, na promoção com desconto de %5 "
      f"vai custar Akz{novo_preco :.2f}")


13#Calcular o aumento de 15% de aumento do salario de um funcionário

salario = float(input("Qual é o Salário do Funcionário Akz:"))
novo_salario = salario + (salario * 15) / 100
print(f" Um funcionário que ganha Akz-{salario}, com o aumento de 15% "
      f"passa a receber Akz-{novo_salario:.2f}")



#14Converter a temperatura de ºC para ºF

celcius = float(input("Insira a temperatura em ºC:"))
fahrenheit = celcius * 1.8 + 32
print(f"A temperatura de {celcius}ºC, corresponde a {fahrenheit}ºF ")


#15Encontrar o valor do aluguel de um carro

dias_alguados = float(input("Quantos dias alugados? "))
kil_rodados = float(input("Quantos Km rodados? "))
total_pagar = (dias_alguados * 60) + (kil_rodados * 0.15)
print(f" O total a pagar é de Akz {total_pagar}")




#16Ler a porção inteira de um numero no Pytonh
from math import trunc #biblioteca para com a fx de mostrar a parte inteira de um numero

num = float(input("Digite um número: "))
par_int = trunc(num)
print(f"O número {num} tem a parte inteira {par_int}")

#16_outro jeiro de eresolver este exercico sem importar fx

num = float(input("Digite um número: "))
par_int = int(num)
print(f"O número {num} tem a parte inteira {par_int}")




#17Calcular a Hipotenusa
import math
cat_opost = float(input("Insira o comprimento do cateto oposto:"))
cat_adjac = float(input("Insira o comprimento do cateto adjacente:"))
hipot = math.sqrt(cat_opost ** 2 + cat_adjac ** 2) # A raiz quadrada também pode ser feita com (1/2)
print(f"O cumprimento da Hipotenusa é {hipot: .2f}")



#17Calcular a Hipotenusa_ outro jeito de fazer o exercicio.

import math
cat_opost = float(input("Insira o comprimento do cateto oposto:"))
cat_adjac = float(input("Insira o comprimento do cateto adjacente:"))
hipot = math.hypot(cat_opost, cat_adjac) # função do python para achar a hipotenusa
print(f"O cumprimento da Hipotenusa é {hipot: .2f}")



#18Calcular o Seno, cosseno e tangente

import math

angulo =  float(input(" Digite o valor que voce deseja: "))

seno = math.sin(math.radians(angulo)) # primeiro deve converter o angulo em radiano
cos = math.cos(math.radians(angulo))
tang = math.tan(math.radians(angulo))


print(f"O Angulo e {angulo} tem o SENO  de de {seno: .2f}")
print(f"O Angulo e {angulo} tem o SENO  de {cos: .2f}")
print(f"O Angulo e {angulo} tem o SENO ´de de {tang:.2f}")




#19Sortear um nome na lista

import random

a1 = input("Insira o nome do 1º aluno: ")
a2 = input("Insira o nome do 2 aluno: ")
a3 = input("Insira o nome do 3º aluno: ")
a4 = input("Insira o nome do 4º aluno: ")

lista = [a1, a2, a3, a4]
escolhido = random.choice(lista)
print(f"O aluno escolhido foi {escolhido}")

"""


#20Sortear a ordem da apresentação

import random

a1 = input("Insira o 1º aluno: ")
a2 = input("Insira o 2º aluno: ")
a3 = input("Insira o 3º aluno: ")
a4 = input("Insira o  4º aluno: ")

lista = [a1, a2, a3, a4]
random.shuffle(lista)
print(f"A ordem da apresentação será")
print(lista)
