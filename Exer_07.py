"""
#63_Fibonanci_impressção dos seus termos

print("-"*30)
print("Sequencia Fibonancia")
print("-"*30)
num = int(input("Quantos termos voce quer mostrar? "))
t1 = 0
t2 = 1
print("~"*30)
print(f"{t1}->{t2}", end="")
cont = 3
while cont <= num:
    t3 = t1 + t2
    print(f"->{t3}", end="")
    t1 = t2
    t2 = t3
    cont = cont + 1
print("-> FIM")
print("~"*30)


#64 While que somo uma sequencia de numero inseridos
soma = 0
cont = 0
num = int(input("insira um numero:"))
while num != 999:
    soma = soma + num
    cont = cont + 1
    num = int(input("insira outro número:"))
print(f"Você digitou {cont} numeros e a Soma deles é {soma} ")

print("ACABOU!!!")


resp = 'S'
soma = 0
cont = 0
media = 0
qtd = 0
maior = 0
menor = 0

while resp in 'Ss':
    num = int(input("Digite um numero:"))
    soma = soma + num
    qtd = qtd + 1
    if qtd == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = input("Quer Continuar [S/N]").upper().strip()[0]
media = soma / qtd

print(f"Você Digitou {qtd} numeros e média é {media}")
print(f"O maior valr é {maior} e menor é {menor}")

print("FIM")



#66 Exercicio do Flag...

soma = 0
cont = 0
while True:
    num = int(input("Digite um Valor (999 para parar): "))
    if num == 999:
        break
    cont = cont + 1
    soma = soma + num
print(f"A soma dos {cont} valores foi {soma}! ")


#67 Tabuada parada por um numero negativo

while True:
    num = int(input("Quer ver a Tabuada de qual valor? "))
    print("-"*30)
    if num < 0:
        break
    for mult in range(1, 11):
        print(f"{num} x {mult} = {num*mult}")
    print("-"*30)
print("PROGRAMA TABUADA ENCERRADO. Volte Sempre")


#68 Jogo do PAR ou IMPAR

from random import randint
v = 0
while True:
    jogador = int(input("Diga um Valor: "))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = input("Par ou Impar?[P/I]:").strip().upper()[0]
    print(f"Você Jogou {jogador} e o Computador {computador} Total de {total}", end=' ')
    print(f"DEU PAR" if total % 2 == 0 else  "DEU IMPAR" )
    if tipo == 'P':
        if total % 2 == 0:
            print("Voce Venceu!!!")
            v = v + 1
        else:
            print("Você Perdeu!!! ")
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print("Você Venceu!!!")
            v = v + 1
        else:
            print("Você Perdeu!!!")
            break
    print("Vamos jogar novamente...")
print(f"GAME OVER! Voce venceu {v} vezes")


#69 Anallise de Dados do Grupo
total18 = totalH = totalM20 = 0
while True:
    idade = int(input("Idade: "))
    sexo = ' '
    while sexo not in 'MF':
        sexo = input("Sexo: [M/F]").strip().upper()[0]
    if idade >= 18:
        total18 = total18 + 1
    if sexo == 'M':
        totalH = totalH + 1
    if sexo == 'F' and idade < 20:
        totalM20 = totalM20 + 1
    resp = ' '
    while resp not in 'SN':
        resp = input("Quer Continuar? [S/N]").strip().upper()[0]
    if resp == 'N':
        break
print(f"O total de pessoas com mais de 18 anos: {total18} ")
print(f"Ao todo temos {totalH} homens cadastrados ")
print(f"E temos {totalM20} mulheres com menos de 20 anos")


#69 Analise dos dados da Loja do super BArato

totalcompra = custo1000 = probarato = menor = cont = 0
barato = ' '
while True:
    nome = input("Nome do Produto: ")
    preco = float(input("Preço Akz: "))
    cont = cont + 1
    totalcompra = totalcompra + preco
    if preco > 1000:
        custo1000 = custo1000 + 1
    if cont == 1 or preco < menor:
        menor = preco
        barato = nome
    resp = ' '
    while resp not in 'SN':
        resp = input("Quer Continuar? [S/N]").strip().upper()[0]
    if resp == 'N':
        break
print(f"O total da compra foi AKZ {totalcompra} ")
print(f"O total de produto custando mais de 1000 AKZ {custo1000} ")
print(f"O produto mais barato foi {nome} que custa AKZ {menor} ")

"""
#70 Caixa Eletronico

print("=" * 30)
print("{:^30}".format("Banco do Geraldo"))
print("=" * 30)
valor = int(input("Que valor você quer sacar? AKZ:"))
total = valor
cedula = 50
totalced = 0
while True:
    if total >= cedula:
        total = total - cedula
        totalced = totalced + 1
    else:
        if totalced > 0:
            print(f"Total de {totalced} cedulas de AKZ {cedula} ")
        if cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 1
        totalced = 0
        if total == 0:
            break
print("=" * 30)
print("Volte sempre ao BANCO")
