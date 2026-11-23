#51_Progressão Aritmetrica
"""
primeiro = int(input("Primeiro termo:"))
razao = int(input("Razao: "))
decimo = primeiro + (10 - 1) * razao
for x in range(primeiro, decimo + razao, razao):
    print(x, end="-> ")
print("ACABOU")

#52_Numeros Primos

num = int(input("digite um numero:"))
total = 0
for x in range(1, num + 1):
    if num % x == 0:
        print("\033[33m",end=' ')
        total = total + 1
    else:
        print("\033[31m", end=' ')
    print(f"{x}", end='')
print(f"\n\033[m0 numero {num} foi divisivel {total} vezes")
if total == 2:
    print("É por isso ele É primo")
else:
    print("É por isso NÃO É PRIMO")



#53_Detector de Políndrpmo

frase = input("Digite uma palavra: ").strip() .upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''
for letra in range(len(junto) -1, -1, -1):
    inverso = inverso + junto[letra]
if inverso == junto:
    print(f" {inverso} é inverso da {frase} e é um Palíndromo")
else:
    print(f" {inverso} é inverso da {frase} mais Não é um Palíndromo")

#utilizando fatiamento
#inverso = junto[::-1]


#54_Analisador de Idades - neste exercico calcula-se primeiro a idade com as condições
from datetime import date
atual = date.today().year
totalmaior = 0
totalmenor = 0
for pess in range(1, 8):
    ano_nasc = int(input(f"Insira o ano Nascimento da {pess}ª:"))
    idade = atual - ano_nasc
    if idade >= 21:
        totalmaior = totalmaior + 1
    else:
        totalmenor = totalmenor + 1
print(f"Ao todo tivesmos {totalmaior} pessoas maiores de idade")
print(f"Ao todo tivesmos {totalmenor} pessoas menores de idade")



#55_Maior e Menor numa sequencia de pesos

maior = 0
menor = 0

for p in range(1, 6):
    peso = float(input(f"insira o peso da {p}ª pessoa:"))
    if p == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso

print(f"O maior peso lido foi de {maior}kg ")
print(f"O menor peso lido foi de {menor}kg ")



#56_Analisador de dados completos
somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho =''
totalmulher = 0
for p in range(1, 5):
    print(f"--------{p}ª Pessoa-----------")
    nome = input("Nome:").strip()
    idade = int(input("Idade:"))
    sexo = input("Sexo [M/F]: ").strip()
    somaidade += idade
    if p == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridadehomem:
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        totalmulher += 1
mediaidade = somaidade / 4
print(f"A média de idade do grupo é de {mediaidade}")
print(f"O homem mais velho tem {maioridadehomem} e se chama {nomevelho}")
print(f"Ao todo são {totalmulher} mulheres com menos de 20 anos")


#57_Ledados exactos com While

sexo = str(input(" Insira o sexo [M/F]:")).strip().upper()[0] #retira os espaços e converte todas as letras para maiuscula
while sexo not in 'MmFf':
    sexo = str(input("Dados invalidos. Por favor, informe o seu sexo:")).strip().upper()[0]
print(f"O Genero {sexo} foi registado com Sucesso")



#58_Sorteio de numero pelo PC
from random import randint
comp = randint(0, 10) # Faz o computador aleitoriamente exibir os numeros
print("-=-" * 20)
print("Vou pensar em um numero entre 0 e 10. tente advinhar...")
print("-=-" *20)
acertou = False
palpites = 0
while not acertou:
    jogador = int(input("Em que numero pensei: ")) # jogador tenta advinhar
    palpites = palpites + 1
    if jogador == comp:
        acertou = True
    else:
        if jogador < comp:
            print("Mais... ten mais uma vez.")
        elif jogador > comp:
            print("Menos... Tente mais uma vez.")
print(f"Acertou com {palpites} tentativas. Parabéns!!!")

#59_Ler dois valores e mostrar MEnu com diferentes operações
from time import sleep
n1 = int(input("Primeiro Valor:"))
n2 = int(input("Segundo Valor:"))
opcao = 0
while opcao != 5:
   #print([1] Somar
    #[2] multiplicar
    #[3] maior
    #[4] novos numeros
    #[5] sair do programa)
    opcao = int(input("Qual é a sua Opção?"))
    if opcao == 1:
        soma = n1 + n2
        print(f"O valor da Soma de {n1} + {n2} é igual a {soma} ")
    elif opcao == 2:
        mult = n1 * n2
        print(f"O Resultado da Multiplicação de {n1} * {n2} é igual a {mult} ")
    elif opcao == 3:
        if n1 > n2:
            print(f"{n1} é maior que {n2}")
        else:
            print(f"{n2} é maior que {n1}")
    elif opcao == 4:
        print("Informe os numeros novamente")
        n1 = int(input("Primeiro Valor:"))
        n2 = int(input("Segundo Valor:"))
    elif opcao == 5:
        print("Finalizando...")
    else:
        print("Opção invalida. Tente novamente")
    print("=-=" * 10)
    sleep(2)
print("Fim do programa! volte sempre")


#60_Factorial de  um numero com While

#from math import factorial
#num = int(input("Digite um numero para calcular o factorial:"))
#fact = factorial(num)
#print(f"O Factoria de {num} é {fact}")

# outra forma de o fazer

num = int(input("Digite um numero para calcular o Factorial:"))
c = num
fact = 1
print(f"Canlculando {num}! ", end='')
while c > 0:
    print(f"{c}", end='')
    print(" x " if c > 1 else " = ", end='')
    fact = fact * c
    c = c - 1
print(f"{fact}")

"""

#61_Prograssão Aritmetrica com While gerador de PA

print("Gerador de PA")
print("-=-" * 10)
primeiro = int(input("Primeiro termo:"))
razao = int(input("Razão da PA:"))
termo = primeiro
cont = 1
while cont <=10:
    print(f"{termo} -> ", end='')
    termo = termo + razao
    cont = cont + 1
print("FIM")




