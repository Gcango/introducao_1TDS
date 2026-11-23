#113 -
"""
def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print("\033[31mERRO por favor, digite um numero inteiro válido.\033[m")
            continue
        except (KeyboardInterrupt):
            print("\n\033[31mUsuário preferiu não digitar esse numero.\033[m")
            return 0
        else:
            return n

def leiaFloat(msg):
    while True:
        try:
            n = float(input(msg))
        except (ValueError, TypeError):
            print("\033[31mERRO por favor, digite um numero inteiro válido.\033[m")
            continue
        except (KeyboardInterrupt):
            print("\n\033[31mUsuário preferiu não digitar esse numero.\033[m")
            return 0
        else:
            return n

#Programa Principal
n1 = leiaInt('Digite um INTEIRO:')
n2 = leiaFloat('Digite um REAL:')
print(f'O VALOR INTEIRO DIGITADO FOI {n1} E O REAL FOI {n2} ')

"""
#114 -

import urllib
import urllib.request

try:
    site = urllib.request.urlopen('http://www.pudim.com.br')
except urllib.error.URLError:
    print("O SITE JORNAL NÃO ESTA ACESSÍVEL NO MOMENTO")
else:
    print("CONSEGUI ACESSAR O SITE DO JORNAL COM SUCESSO")
    print(site.read())



