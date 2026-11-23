"""
#90

aluno = dict()
aluno['nome'] = input("Nome: ")
aluno['media'] = float(input(f"Média de {aluno['nome']}: "))
if aluno['media'] >= 7:
    aluno['situação'] = 'Aprovado'
elif 5 <= aluno['media'] < 7:
    aluno['situação'] = 'Recuperação'
else:
    aluno['situação'] = 'Reprovado'
print('-=' * 30)
for k, v in aluno.items():
    print(f' - {k} é igual a {v} ')


#91

from random import randint
from time import sleep
from operator import itemgetter  # organiza o dicionário pelos suas chaves
jogo = {'jogador1': randint(1, 6),
         'jogador2': randint(1, 6),
         'jogador3': randint(1, 6),
         'jogador4': randint(1, 6)}
ranking = list()
print("Valores Sorteados:")
for k, v in jogo.items():
    print(f"{k} tirou {v} no dado.")
    sleep(1)
ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)
print('-=' * 30)
print(" == RANKING DOS JOGADORES ==")
for i, v in enumerate(ranking):
    print(f" {i+1}º lugar: {v[0]} com {v[1]}.")
    sleep(1)


#92 -
from datetime import datetime # para assumir a data do PC
dados = dict()
dados['nome'] = input("Nome: ")
nasc = int(input("Ano de Nascimento: "))
dados['idade'] = datetime.now().year - nasc
dados['ctps'] = int(input('Carteira de Trabalho: '))
if dados['ctps'] != 0:
    dados['contratação'] = int(input("Ano de Contratação: "))
    dados['salario'] = float(input("Salário AKZ:"))
    dados['aposentadoria'] = dados['idade'] + ((dados['contratação'] + 35) - datetime.now().year)
print('-=' * 30)
for k, v in dados.items():
    print(f' - {k} tem o valor: {v}')




#93 -
jogador = dict()
partidas = list()
jogador['nome'] = input("Nome do Jagador: ")
tot = int(input(f"Quantas Partidas {jogador['nome']} jogou?- "))
for c in range(0, tot):
    partidas.append(int(input(f"    Quantos gols na partida {c+1}ª- ")))
jogador['gols'] = partidas[:]
jogador['total'] = sum(partidas)
print('-=' * 30)
print(jogador)
print('-=' * 30)
for k, v in jogador.items():
    print(f" O campo {k} tem o valor {v} ")
print('-=' * 30)
print(f"O jogador {jogador['nome']} jogou {len(jogador['gols'])}  partidas.")
for i, v in enumerate(jogador['gols']):
    print(f"   => Na {i+1}ª partida, fez {v} gols.")
print(f" Foi um total de {jogador['total']} gols. ")




#94 -
galera = list()
pessoa = dict()
soma = media = 0
while True:
    pessoa.clear()
    pessoa['nome'] = input("Nome: ")
    while True:
        pessoa['sexo'] = input("Sexo[M/F]:").upper()[0]
        if pessoa['sexo'] in 'MF':
            break
        print("ERRO! POR FAVOR, DIGITE APENAS M OU F.")
    pessoa['idade'] = int(input("Idade: "))
    soma = soma + pessoa['idade']
    galera.append(pessoa.copy())
    while True:
        resp = input("Deseja Continuar?[S/N]: ").upper()[0]
        if resp in 'SN':
            break
        print("ERRO! RESPONDA APENAS COM S OU N")
    if resp == 'N':
        break
print("-=" * 30)
print(f" A) Ao todo temos {len(galera)} pessoas cadastradas ")
media = soma / len(galera)
print(f" B) A média de idade é de {media:5.2f} anos.")
print(f" C) As mulheres cadastradas foram", end='')
for p in galera:
    if p['sexo'] in 'Ff':
        print(f" {p['nome']}", end='')
print()
print(f" D) Lista de pessoas que estão acima da média: ")
for p in galera:
    if p['idade'] >= media:
        print('   ', end='')
        for k, v in p.items():
            print(f" {k} = {v}; ", end='')
        print()
print('<< ENCERRADO >>')

"""


#95 -

time = list()
jogador = dict()
partidas = list()
while True:
    jogador.clear()
    jogador['nome'] = input("Nome do Jagador: ")
    tot = int(input(f"Quantas Partidas {jogador['nome']} jogou?- "))
    partidas.clear()
    for c in range(0, tot):
        partidas.append(int(input(f"    Quantos gols na partida {c+1}ª- ")))
    jogador['gols'] = partidas[:]
    jogador['total'] = sum(partidas)
    time.append(jogador.copy())
    while True:
        resp = input("Deseja Continuar[S/N]").upper()[0]
        if resp in 'SN':
            break
        print("ERRO! RESPONDA APENAS COM SIM OU NÃO")
    if resp == 'N':
        break
print('-=' * 30)
print('cod', end='')
for i in jogador.keys():
    print(f"{i:<15}", end='')
print()
print('-' * 40)
for k, v in enumerate(time):
    print(f" {k:>3} ", end='')
    for d in v.values():
        print(f"{str(d):<15}", end='')
    print()
print("-" * 40)
while True:
    busca = int(input("Mostrar dados de qual Jogador? [999 para PARAR]: "))
    if busca == 999:
        break
    if busca >= len(time):
        print(f"ERRO! NÃO EXISTE JOGADOR COM CÓDIGO {busca}!")
    else:
        print(f" -- LEVANTAMENTO DO JOGADOR {time[busca]['nome']}: ")
        for i, g in enumerate(time[busca]['gols']):
            print(f'   No jogo {i+1} fez {g} gols.')
    print('-' * 40)
print(" <<VOLTE SERMPRE>> ")


