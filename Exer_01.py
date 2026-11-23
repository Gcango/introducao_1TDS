import math
#1
"""
var = input("Digite algo: ")
print("o tippo primitivo deste valot é ", type(var))
print("Soo tem espaço?", var.isspace())
print("É numérico ", var.isnumeric())
print("É Alfabético? ", var.isalpha())
print("É alfanumérico?", var.isalnum())
print("Esta em maiuscas", var.isupper())
print("Esta em minusculas", var.islower())
print("Esta capitalizada?", var.istitle())

#2
valor = (input("Insira um valor:"))

if not valor.isnumeric():
    print("Você Precisa digitar apenas números")
else:
    valor = int(valor)

    ant = valor - 1
    suc = valor + 1

    print(f"O {valor} tem o Antecessor {ant} e o Sucessor {suc}")

#3
valor = input("Insira um valor: ")

valor = int(valor)

dobro = valor * 2
triplo = valor * 3
quadrado = math.sqrt(valor)

print(f"O dobro de {valor} é {dobro}")
print(f"O triplo de {valor} é {triplo}")
print(f"A raiz Quadrada de {valor} é {quadrado: .2f}")


#4
nota1 = float(input("insira a primeira nota: "))
nota2 = float(input("insira a segunda nota: "))

media = (nota1 + nota2) / 2

print(f" A média de {nota1} e {nota2} é {media: .2f} ")


#5
valor = int(input("Insira o valor em metros: "))

kilometro = valor / 1000
hectometro = valor / 100
decametro = valor / 10
decimetro = valor / 0.1
centimetro = valor * 100
milimetro = valor * 1000

print(f"A Medida de {valor} corresponde a: ")
print(f" {kilometro}Km")
print(f" {hectometro}hm")
print(f" {decametro}dam")
print(f" {decimetro}dm")
print(f" {centimetro}cm")
print(f" {milimetro}mm")

#6


Num = int(input("Insira um numero: "))

for i in range(1,11):
    print(Num,"x",i, "=",Num*i)

num = int(input("Digite um numero: "))
print("-" * 12)
print("{} x {:2} = {}".format(num, 1, num*1))
print("{} x {:2} = {}".format(num, 2, num*2))
print("{} x {:2} = {}".format(num, 3, num*3))
print("{} x {:2} = {}".format(num, 4, num*4))
print("{} x {:2} = {}".format(num, 5, num*5))
print("{} x {:2} = {}".format(num, 6, num*6))
print("{} x {:2} = {}".format(num, 7, num*7))
print("{} x {:2} = {}".format(num, 8, num*8))
print("{} x {:2} = {}".format(num, 9, num*9))
print("{} x {:2} = {}".format(num, 10, num*10))

"""

#7
moeda_akz = float(input("Insira o dinheiro em AkZ: "))

moeda_usd = (moeda_akz * 1) / 420

print(f" {moeda_akz}AKz equivale a {moeda_usd: .2f}Usd")






