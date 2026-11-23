"""
#72 - Tuplas
cont = ('zero', 'um', 'dois', 'tres', 'quatro','cinco','seis',
        'sete', 'oito', 'nove', 'dez','onze', 'doze', 'treze',
        'catorze', 'quinze', 'dezaseis', 'dezasete','dezoito',
        'dezanove','vinte')

while True:
    numero = int(input("Digite um numero entre 0 e 20: "))
    if 0 <= numero <= 20:
        break
    print("Tente Novamente.", end=" ")

print(f"VOCÊ DIGITOU O NÚMERO: {cont[numero]}")

resp = ' '
while resp not in 'SN':
    resp = input("Quer Continuar? [S/N]").strip().upper()[0]
    if resp == 'N':
        break

73 -
times = ('Da Agosto', 'Petro', 'Asa', 'Inter', 'Acad Lobito','Progresso','Spor Huila',
        'Kabuscorp', 'KuandoKub', '1ºMaio', 'Barcelona','Santos', 'Madrid', 'Atletico',
        'Sevilha', 'Getafes', 'Espapnhol', 'Man city','Man Unit',
        'Arsenal','Chelsea')
print("-=-" * 15)
print(f"Lista do Girabola: {times}")
print("-=-" * 15)
print(f"O 5 primeiros são {times[0:5]}")
print("-=-" * 15)
print(f"Os 4 ultimos do campeonato são: {times[-4:]} ")
print("-=-" * 15)
print(f"Times em ordem alfabética: {sorted(times)} ")
print("-=-" * 15)
print(f"O Barcelona esta na {times.index('Barcelona')}º posição" )
print("-=-" * 15)


#74 -
from random import randint
num = (randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10),
       randint(1, 10))
print(f"Os Valores sorteados foram: ", end=' ')
for n in num:
    print(f" {n} ", end=' ')
print(f"\n maior valor sorteado foi {max(num)} ")
print(f"O menor valor sorteado foi {min(num)}")


#75 -
num = (int(input("Digite um número: ")),
       int(input("Digite outro número: ")),
       int(input("Digite mais número: ")),
       int(input("Digite o último número: ")))

print(f"Os numeros Digitados Foram:{num}")
print(f"O valor 9 apareceu na {num.count(9)} vezes ")
if 3 in num:
    print(f"O valor 3 apareceu na {num.index(3)+1}ª posição")
else:
    print(f"O valor 3 não foi digitado em nuenhuma posição ")
print("Os valores pares digitados foram ", end=' ')
for n in num:
    if n % 2 == 0:
        print(n, end=' ')



#76 -

listagem = ('Arroz', 1.75, 'Milho', 2, 'Trigo', 15.90,
            'Fuba', 25, 'Frango', 4.20, 'Carne',9.99,
            'Porco', 120.30, 'Galinha',22.30, 'Febras', 34.90)

print('-' * 40)
print(F"{'LISTAGEM DE PREÇOS'}")
print('-' * 40)
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f"{listagem[pos]:.<30}", end='')
    else:
        print(f"AKZ {listagem[pos]:>7.2f}")
print('-' * 40)




#77 -

palavra = ('aprender', 'programar', 'linguagem', 'python',
           'curso', 'gratis', 'estudar', 'praticar', 'trabalhar',
           'geraldo', 'mercado', 'programador', 'futuro')

for p in palavra:
    print(f"\nNa palavra {p.upper()} temos ", end=' ')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')



#78 - Começo da Lista

lista1 = []
maior = 0
menor = 0
for c in range(0, 5):
    lista1.append(int(input(f"Digite um valor para a posição {c}: ")))
    if c == 0:
        maior = menor = lista1[c]
    else:
        if lista1[c] > maior:
            maior = lista1[c]
        if lista1[c] < menor:
            menor = lista1[c]

print("=-" * 30)
print(f"Você digitou os valores {lista1}")
print(f"O maior valor digitado é {maior} na posição ", end='')
for i, v in enumerate(lista1):
    if v == maior:
        print(f"{i}...", end='')
print()
print(f"O menor valor digitado é {menor} na posição ", end='')
for i, v in enumerate(lista1):
    if v == menor:
        print(f"{i}...", end='')
print()
print("=-" * 30)




#79 -

num = list()
while True:
    numero = int(input("Digite um Valor: "))
    if numero not in num:
        num.append(numero)
        print("Valor adicionado com Sucesso...")
    else:
        print("Valor Duplicado! Não vou adicionar...")
    r = input("Quer continuar? [S/N]")
    if r in 'Nn':
        break
print("=-" * 30)
num.sort()
print(f"Voce Digitou os valores {num}")



#80 -

lista = []
for c in range(0, 5):
    num = int(input("Digite um valor: "))
    if c == 0 or num > lista[-1]:
        lista.append(num)
        print("Adicionado ao final da Lista...")
    else:
        pos = 0
        while pos < len(lista):
            if num <= lista[pos]:
                lista.insert(pos, num)
                print(f"Adicionado na posição {pos} da lista... ")
                break
            pos = pos + 1
print("=-" * 30)
print(f"Os valores digitados em ordem foram {lista}")




#81 -

valores = []
while True:
    valores.append(int(input("Digite um valor: ")))
    resp = input("Quer continuar? [S/N]")
    if resp in 'Nn':
        break
print("=-" * 30)
print(f"Você Digitou {len(valores)} elementos ")
valores.sort(reverse=True)
print(f"os valores em ordem decrescente são {valores}")
if 5 in valores:
    print(f"O valor 5 faz parte da lista!")
else:
    print("Não foi encontrado o valor 5 na lista!")





#82 -

listaori = []
listapar = []
listaimp = []

while True:
    listaori.append(int(input("Digite um número: ")))
    resp = input("Que continuar? [S/N]")
    if resp in 'Nn':
        break
for i, v in enumerate(listaori):
    if v % 2 == 0:
        listapar.append(v)
    elif v % 2 == 1:
        listaimp.append(v)
print("=-" * 30)
print(f"Você Digitou {len(listaori)} elementos ")
print(f"A lista completa é {listaori}")
print(f"A lista com elementos Par é {listapar}")
print(f"A lista com elementos IMPAR é {listaimp}")



#83 -
exp = input("Digite a expressão: ")
pilha = []
for simb in exp:
    if simb == '(':
        pilha.append('(')
    elif simb == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            break
if len(pilha) == 0:
    print(f"A sua expressão esta Válida!")
else:
    print("A sua expressão esta Errada!")


#84 - Listas compostas

temp = []
princ = []
maior = menor = 0

while True:
    temp.append(input("Nome: "))
    temp.append(float(input("Peso: ")))
    if len(princ) == 0:
        maior = menor = temp[1]
    else:
        if temp[1] > maior:
            maior = temp[1]
        if temp[1] < menor:
            menor = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = input("Quer Continuar? [S/N]")
    if resp in 'nN':
        break
print("-=" * 30)
print(f"Ao todo voce Cadastrou {len(princ)} pessoas. ")
print(f"O maior peso foi de {maior}Kg. Peso de ", end='')
for p in princ:
    if p[1] == maior:
        print(f"[{p[0]}]", end='')
print()
print(f"O menor peso foi de {menor}Kg. Peso de ", end='')
for p in princ:
    if p[1] == menor:
        print(f"[{p[0]}]", end='')
print()



#85
listageral = [[], []]
valor = 0
for c in range(1, 8):
    valor = int(input(f"Digite o {c}º valor: "))
    if valor % 2 == 0:
        listageral[0].append(valor)
    else:
        listageral[1].append(valor)
print("-=" * 30)
listageral[0].sort()
listageral[1].sort()
print(f"Os valores pares digitados foram {listageral[0]}")
print(f"Os valores impares digitados foram {listageral[1]}")



#86

matrizgeral = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        matrizgeral[l][c] = int(input(f"Digite um valor par [{l}, {c}]: "))
print("-=" * 30)
for l in range(0, 3):
    for c in range(0, 3):
        print(f"[{matrizgeral[l][c]:^5}]", end='')
    print()




#87 -

matrizgeral = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
somapar = 0
maior = 0
somacol = 0
for l in range(0, 3):
    for c in range(0, 3):
        matrizgeral[l][c] = int(input(f"Digite um valor par [{l}, {c}]: "))
print("-=" * 30)
for l in range(0, 3):
    for c in range(0, 3):
        print(f"[{matrizgeral[l][c]:^5}]", end='')
        if matrizgeral[l][c] % 2 == 0:
            somapar = somapar + matrizgeral[l][c]
    print()
print("-=" * 30)
print(f"A soma dos valores pares é {somapar} ")
for l in range(0, 3):
    somacol = somacol + matrizgeral[l][2]
print(f"A soma dos valores da terceira coluna é {somacol} ")
for c in range(0, 3):
    if c == 0:
        maior = matrizgeral[1][c]
    elif matrizgeral[1][c] > maior:
        maior = matrizgeral[1][c]
print(f"O maior valor da segunda linha é {maior}")



#88 -

from random import randint
from time import sleep
lista = list()
jogos = list()
print('-' * 30)
print("   JOGA NA MEGA SENA    ")
print('-' * 30)
qtd = int(input("Quantos jogos voce quer que eu sorteie?"))
total = 1
while total <= qtd:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont = cont + 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    total = total + 1
print('-=' * 3, f"SORTEANDO {qtd} JOGOS ", '-=' * 3)
for i, l in enumerate(jogos):
    print(f"Jogo {i+1}: {l}")
    sleep(1)

print('-=' * 5, f"SORTEANDO {qtd} JOGOS ", '-=' * 5)

"""



#89 -


ficha = list()
while True:
    nome = input("Nome: ")
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    media = (nota1 + nota2) / 2
    ficha.append([nome,[nota1, nota2], media])
    resp = input("Quer continuar? [S/N] ")
    if resp in "Nn":
        break
print("-=" * 30)
print(f"{'N':<4}{'NOME':<10}{'MEDIA':>8}")
print("-" * 26)
for i, a in enumerate(ficha):
    print(f"{i:<4}{a[0]:<10}{a[2]:>8.1f}")
while True:
    print("-" * 35)
    opc = int(input("Mostrar notas de qual aluno? (999 interromper):"))
    if opc == 999:
        print("Finalizando...")
        break
    if opc <= len(ficha) - 1:
        print(f"Notas de {ficha[opc][0]} sao {ficha[opc][1]}")

    print("<<<<VOLTE SEMPRE>>>>>")



