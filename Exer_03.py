"""
##21######################
import pygame
pygame.init()
pygame.mixer.music.load("Exer_03.mp3 inserir aqui a mmusica")
pygame.mixer.music.play()
pygame.event.wait()

#22##########################

nome = input("Insira o seu nome:").strip()

print(f"O seu nome com todas as letra maiuscula é {nome.upper()}")
print(f"O seu nome com todas as letra minuscula é {nome.lower()}")
print(f"O seu nome tem",(len(nome) - nome.count(' ')),"letras")
print("O seu primemiro nome tem {} letras" .format(nome.find(' ')))

#separa = nome.split()
#print('seu primeiro nome é {} e ele tem {} letras' .format(separa[0], len(separa[0])))

#23############

num = int(input("informe um numero: "))
uni = num // 1 % 10
dez = num // 10 % 10
cen = num // 100 % 10
mil = num // 1000 % 10

print(f"Analisando o numero {num} ")
print(f"Unidade:{uni} ")
print(f"Dezenas:{dez} ")
print(f"Centena:{cen} ")
print(f"Milhar:{mil} ")



#24 verificar onde nasceu

cid = input("Em que cidade Nasceu? ").strip()
print(cid[:5].upper() == 'SANTO')

#25 verificar se no nome tem SILVA

nome = input("Em que cidade Nasceu? ").strip()
print('Seu nome tem Silva? {}' .format('silva' in nome.lower()))


#26 Contagem e posição de uma letra numa frase

frase = input("Digite uma frase:").upper().strip()
print("A letra A apenas aparece {} vezes na frase".format(frase.count('A')))
print("A primeira letra A apareceu na posição {}".format(frase.find('A') + 1))
print("A ultima letra A apareceu na posição {}".format(frase.rfind('A')+1))



#27 Ler o nome completo e exibir o primeiro e o utimo nome

n = input("Digite o nome completo: ").strip()
nome = n.split()
print("Muito prazer em te conhecer!")
print("Seu primeiro nome é {}" .format(nome[0]))
print("Seu primeiro nome é {}" .format(nome[-1]))
#outro jeito print("Seu primeiro nome é {}" .format(nome[len(nome)-1)))



#28 Computador pensa num numero e o utilizador tenta advinhar

from random import randint
from time import sleep
comp = randint(0, 5) # Faz o computador aleitoriamente exibir os numeros
print("-=-" * 20)
print("Vou pensar em um numero entre 0 e 5. tente advinhar...")
print("-=-" *20)
jogador = int(input("Em que numero pensei? ")) # jogador tenta advinhar
print("PROCESSANDO...")
sleep(2)
if jogador == comp:
    print("Parabens! Voce consegui me vencer")
else:
    print(f"Ganhei! Eu pensei no numero {comp} e não no numero {jogador} ")


#29 Velocidade de um carro

veloc = float(input("Insira a velocidade do carro:"))
if veloc > 80:
    veloc2 = veloc - 80  # OUTRO geito para calcular multa = (velocidade - 80)*7
    multa = veloc2 * 7
    print(f"STOP!, você excedeu o limete de velocidade que é de 80Km/h")
    print(f"Você deve pagar uma multa de {multa: .2f} AKZ")
print("Tenha Bom dia e dirige com segurança!!!")

"""
#30 PAR ou IMPAR

num = int(input("Me diga um Número: "))
if num % 2 == 0:
    print(f"O numero {num} é PAR ")
else:
    print(f"O numero {num} é IMPAR")


