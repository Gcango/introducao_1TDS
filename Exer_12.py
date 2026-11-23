#n = int(input("insira um valor:"))
#for x in range(5):
    #print(x)

#for x in [0, 1, 2, 3, 4]:
    #print(x)

#for x in range(1, 5):
    #print(x)

#for x in [1, 2, 3, 4]:
    #print(x)
"""
while True:
    n = int(input("insira um numero:"))
    if not n:
        print("FIM")
        break
    fat = 1
    for x in range(n):
        fat *= x + 1
    print(fat)



while True:
    ent = int(input("Digite um Numero:"))
    if not ent:
        print("Fim do laço")
        break
    if ent < 0:
        print("Não é possivel calcular o fatorial")
        continue
    fat = 1
    for x in range(ent):
        fat*= x + 1
    print(fat)



lanche = ('hamburguer', 'suco', 'pudim', 'pizza','batata frita')
#for comida in lanche:
    #print(f"Eu vou comer {comida} ")
#print("Comi pra caramba")

#for cont in range(0, len(lanche)):
   # print(f"Eu vou comer {lanche[cont]} na posição {cont} ")
#print("Comi pra caramba")

for pos, comida in enumerate(lanche):
    print(f"Eu vou comer {comida} na posição {pos}")
print("COmi pra caramba")



def mostrarlinha():
    print('-----------------------------')


mostrarlinha()
print('SISTEMA DE ALUNOS ')
mostrarlinha()
mostrarlinha()
print('SISTEMA DE ALUNOS ')
mostrarlinha()
mostrarlinha()
print('SISTEMA DE ALUNOS ')
mostrarlinha()



def lin():
    print('-' * 30)

lin()
print('Geraldo Cangondo')
lin()
lin()
print('Geralda Cangondo')
lin()
lin()
print('leonel Cangondo')
lin()
lin()
print('Zélia Cangondo')
lin()



def titulo(txt):
    print('-' * 30)
    print(txt)
    print('-' * 30)


titulo(' CURSO EM VIDEO ')
titulo(' GERALDO ERNESTO ')
titulo(' ERNESTO CANGONDO ')



def soma(a, b):
    s = a + b
    print(s)

soma(4, 5)
soma(8, 9)
soma(2, 1)


def soma(a, b):
    print(f'A = {a} e B = {b}')
    s = a + b
    print(f'A soma A + b = {s}')


soma(a=5, b=4)
soma(7, 8)




def contador(*num):
    tam = len(num)
    print(f'Recebi os valores {num} e são ao todo {tam} numeros ')


contador(2, 1, 7)
contador(8, 5)
contador(8, 1, 5, 2)



def soma(*valores):
    s = 0
    for num in valores:
        s = s + num
    print(f'Somando os valores {valores} temos {s}')


soma(5, 2)
soma(2, 9, 4)




def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] = lst[pos] * 2
        pos = pos + 1

valores = [6, 3, 9, 1, 0, 2]
dobra(valores)
print(valores)

"""


def fat(n):
    f = 1
    for c in range(1, n+1):
        f = f * c
    return f


num = int(input("Digite um valor:"))
fator=fat(num)
print(f"O factorial de {num} é {fator} ")

