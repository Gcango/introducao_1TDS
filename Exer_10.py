"""
#Funções

#96 -
def area(larg, comp):
    a = larg * comp
    print(f"A area de terreno {larg}x{comp} é de {a}m2.")


#Programa principal
print(" Controle de Terrenos ")
print("-" * 20)
l = float(input("Largura (m): "))
c = float(input("Comprimento (m): "))
area(l, c)




#97 -

def escreva(msg):
    tam = len(msg) + 4
    print("~" * tam)
    print(f"{msg}")
    print("~" * tam)

#Programa principal
escreva("Geraldo E. M. Cangondo")
escreva("Gerlada em PT")
escreva("Cale")




#98 -

from time import sleep

def contador (i, f, p):
    if p < 0:
        p = p * -1
    if p == 0:
        p = 1
    print("-" * 20)
    print(f"Contagem de {i} até {f} de {p} em {p} ")
    sleep(2.5)
    if i < f:
        cont = i
        while cont <= f:
            print(f" {cont}-> ", end='', flush=True)
            sleep(0.5)
            cont = cont + p
        print(" FIM ")
    else:
        cont = i
        while cont >= f:
            print(f" {cont}-> ", end='', flush=True)
            sleep(0.5)
            cont = cont - p
        print(" FIM ")

#Programa Principal
contador(1, 10, 1)
contador(10, 0, 2)
print("-" * 20)
print(f"Agora é a sua vez de personalizar a contagem!")
ini = int(input("Inicio: "))
fim = int(input("Fim: "))
pas = int(input("Passo: "))
contador(ini, fim, pas)



#99 -

from time import sleep

def maior(* num):
    cont = maior = 0
    print("-=" * 30)
    print("Analisando os valores passados...")
    for valor in num:
        print(f"{valor} ", end='', flush=True)
        sleep(0.3)
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor
        cont = cont + 1
    print(f" Foram informados {cont} valores ao todo.")
    print(f"O maior valor informado foi {maior}.")


#Programa principal
maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()


#100 -

from random import randint
from time import sleep

def sorteia(lista):
    print("Sorteando 5 valores da lista: ", end='')
    for cont in range(1, 5):
        n = randint(1, 10)
        lista.append(n)
        print(f" {n} ", end='', flush=True)
        sleep(0.5)
    print()


def somaPar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma = soma + valor
    print(f"Somando os valores Pares de {lista}, temos {soma}")


#Programa principal
numeros = list()
sorteia(numeros)
somaPar(numeros)



#101 -


def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'Com {idade} anos: Não Vota.'
    elif 16 <= idade < 18 or idade > 65:
        return f'Com {idade} anos: Voto Opcional'
    else:
        return f'Com {idade} anos: Voto Obrigatório'


#Programa Principal
Ano_nac = int(input("EM que ano nasceu?: "))
print(voto(Ano_nac))



#102 -

def fatorial(n, show=False):
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(c, end='')
            if c > 1:
                print(' x ', end='')
            else:
                print(' = ', end='')
        f = f * c
    return f

#Programa Principal
num = int(input("Insira um Numero: "))
print(f"O Fatorial de {num} é-> ", end='')
print(fatorial(num, show=True))




#103 -

def ficha(jog="<desconhecido>", gol=0):
    print(f"O jogador {jog} fez {gol} gol(s) no campeonato.")


#programa Principal
n = input("Nome do Jogador: ")
g = input("Numero de Gols: ")
if g.isnumeric():
    g = int(g)
else:
    g = 0
if n.strip() == '':
    ficha(gol=g)
else:
    ficha(n, g)



#104 -

def leiaInt(msg):
    ok = False
    valor = 0
    while True:
        n = input(msg)
        if n.isnumeric():
            valor = int(n)
            ok = True
        else:
            print(f"ERRO! Digite um numero inteiro Valido")
        if ok:
            break
    return valor


#Programa Principal
n = leiaInt('Digite um numero:')
print(f'Você Acabou de Digitar o numero {n} ')


#105 -

def notas(*n, sit=False):
    r = dict()
    r['tota'] = len(n)
    r['maior'] = max(n)
    r['menor'] = min(n)
    r['media'] = sum(n)/len(n)
    if sit:
        if r['media'] >= 7:
            r['situacao'] = 'BOA'
        elif r['media'] >= 5:
            r['sitaucao'] = 'RAZOÁVEL'
        else:
            r['situacao'] = 'RUIM'
    return r


#Programa Principal
resp = notas(5.5, 2.5, 1.5, sit=True)
print(resp)



"""

#106 -

from time import sleep

c = ('\033[m',
     '\033[0;30;41m',
     '\033[0;30;42m',
     '\033[0;30;43m',
     '\033[0;30;44m',
     '\033[0;30;45m',
     '\033[7;30m');

def ajuda(com):
    titulo(f'Acessando o manuel do comando \'{com}\'', 4)
    print(c[6], end='')
    help(com)
    print(c[0], end='')
    sleep(2)


def titulo(msg, cor=0):
    tam = len(msg) + 4
    print(c[cor], end='')
    print('~' * tam)
    print(f'{msg}')
    print('~' * tam)
    print(c[0], end='')
    sleep(1)

#Programa Principal
comando = ''
while True:
    titulo('SISTEMA DE AJUDA PyHELP', 2)
    comando = input("Função ou Biblioteca > ")
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('ATÉ LOGO!', 1)





