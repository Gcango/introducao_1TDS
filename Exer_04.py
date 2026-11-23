#31 - Calcular o preço da Viagem com base na Kilometragem
"""
dist = float(input("Qual é a diatância da Viagem KM: "))
if dist <= 200:
    preco = dist * 0.50 # outra forma de representar este exercicio preco = dist * 0.50 if dist <= 200 else dist * 0.45
    print(f"O preço da viagem de {dist} KM é {preco: .2f} AKZ")
else:
    preco = dist * 0.45
    print(f"O preço da viagem de {dist} KM é {preco: .2f} AKZ")


#32 - Ano Bissexto
from datetime import date
ano = int(input("Insira o Ano a sua escolha:"))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f" O ano de {ano} é um BISSEXTO ")
else:
    print(f" O ano de {ano} NÃO É BISSEXTO ")



#33 - Avaliação da maior e menor dos valores inseridos

valor1 = int(input("Primeiro Valor: "))
valor2 = int(input("Segundo Valor: "))
valor3 = int(input("Terceiro Valor: "))

if valor1 > valor2 and valor1 > valor3:
    print(f" O {valor1} é o maior numero digitado")
elif valor2 > valor3:
    print(f"O {valor2} é o maior numero digitado")
else:
    print(f"O {valor3} é maior numero digitado")

if valor1 < valor2 and valor1 < valor3:
    print(f" O {valor1} é o menor numero diigtado")
elif valor2 < valor3:
    print(f"O {valor2} é menor numero digitado")
else:
    print(f"O {valor3} é o menor numero digitado")

#Outro geito de resolver

valor1 = int(input("Primeiro Valor: "))
valor2 = int(input("Segundo Valor: "))
valor3 = int(input("Terceiro Valor: "))

#verificando quem é o menor

menor = valor1
if valor2 < valor1 and valor2 < valor3:
    menor = valor2
if valor3 < valor1 and valor3 < valor2:
    menor = valor3

#Verificando quem o maior
maior = valor1
if valor2 > valor1 and valor1 > valor3:
    maior = valor2
if valor3 > valor1 and valor3 > valor2:
    maior = valor3
print(f" O {maior} é MAIOR valor digitado")
print(f" O {menor} é MENOR valor digitado")



#34 - Calculo do Aumento do Salario por %

salario = float(input("Qual é o seu salário em AKZ: "))
if salario <= 1250:
    sal_no vo = (salario + (salario * 15)/100)
    print(f"Quem ganhava de {salario} passa a ganhar um salario novo de {sal_novo: .2f} AKZ  ")
else:
    sal_novo = (salario + (salario * 10)/100)
    print(f"Quem ganhava de {salario} passa a ganhar um salario novo de {sal_novo: .2f} AKZ ")


#35 - retas que formam um triangulo
print("-="*30)
print("Analisador de Triangulo")
print("-="*30)

reta1 = float(input("Insira o valor da primeira reta:"))
reta2 = float(input("Insira o valor da segunda reta:"))
reta3 = float(input("insira o valor da terceira reta:"))

if reta1 + reta2 > reta3 and reta1 + reta3 > reta2 and reta3 + reta2 > reta1:
    print(f" Os pontos ({reta1}, {reta2}, {reta3}) PODEM FORMAR UM TRIANGULO")
else:
    print(f" Os pontos ({reta1}, {reta2}; {reta3}) NÃO FORMAM UM TRIANGULO")

#36 - Pagamento por prestação
#nome = input("Insira o seu nome:")
custo_casa = float(input("Insira o valor da casa:"))
salario = float(input("O Seu Salário:"))
anos_apagar = int(input("Em quantos anos vai pagar?:"))
prest_mensal = custo_casa / (anos_apagar * 12)
porcent = (salario * 30) / 100

if prest_mensal > porcent:
    print(f"Para pagar a casa de {custo_casa} em {anos_apagar} a sua prestação"
          f" mensal será de {prest_mensal: .2f} e O CRÉDITO NÃO PODE SER CONCEDIDO")
else:
    print(f"Para pagar a casa de {custo_casa} em {anos_apagar} a sua prestação"
          f" mensal será de {prest_mensal: .2f} e O CRÉDITO É CONCEDIDO")


#37 - COnversão para base numerica

num = int(input("Digite um numero inteiro:"))
print("Escolha uma base para conversão")
print("[1] Converter para BINÁRIO")
print("[2] Converter para OCTAL")
print("[3] Converter para HEXADECIMAL")
opcao = int(input(" A Sua opção é:  "))
if opcao == 1:
    print("{} convertido para BINÁRIO é igual a {}" .format(num, bin(num) [2:]))
elif opcao == 2:
    print("{} convertido para OCTAL é igual a {}".format(num, oct(num) [2:]))
elif opcao == 3:
    print("{} convertido para HEXADECIMAL é igual a {}".format(num, hex(num) [2:]))
else:
    print(f"Opção invalida, tente novamente com as opções [1],[2] e [3]")


#38 - Maior/menor ou igual entre dois numeros

pri_valor = int(input("Insira o primeiro valor:"))
seg_valor = int(input("Insira o segundo valor:"))

if pri_valor > seg_valor:
    print(f"{pri_valor} é MAIOR")
    print(f"{seg_valor} é MENOR")
elif seg_valor > pri_valor:
    print(f"{seg_valor} é MAIOR")
    print(f"{pri_valor} é MENOR")
else:
    print(f"{pri_valor} é igual a {seg_valor}")


#39 - Alistamento

from datetime import date
ano_actual = date.today().year

ano_nascto = int(input("insira o seu ano de Nascimento:"))
idade = ano_actual - ano_nascto

if idade == 18:
    print(f"Quem nasceu em {ano_nascto} tem {idade} anos em {ano_actual}")
    print(f"Você deve se ALISTAR IMEDIATAMENTE")
elif idade > 18:
    tem_alistado = idade - 18
    alistamento = ano_actual - tem_alistado
    print(f"Quem nasceu em {ano_nascto} tem {idade} anos em {ano_actual}")
    print(f"Você deveria ter se alistado a {tem_alistado} anos")
    print(f"Seu alistamento foi {alistamento} ")
else:
    falta_alistado = 18 - idade
    ano_rest = ano_actual + falta_alistado
    print(f"Quem nasceu em {ano_nascto} tem {idade} anos {ano_actual}")
    print(f"Ainda faltam {falta_alistado} anos para o alistamento")
    print(f"Seu alistamento será {ano_rest} ")

"""

#40 -  calulo da média e resultado de aprovado/reprovado e recuperação

nota1 = float(input("Insira a Primeira Nota:"))
nota2 = float(input("Insira a Segunda Nota: "))

media_final = (nota1 + nota2) / 2

if media_final >= 7:
    print(f"APROVADO com {media_final} valor")
elif media_final >= 5 and media_final <= 6.9:
    print(f"RECUPERAÇÃO com {media_final} valor")
else:
    print(f"REPROVADO COM {media_final} valor")