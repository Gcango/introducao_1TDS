"""

import uetis

num = int(input("Digite um valor:"))
fat = uetis.fatorial(num)
print(f"O fatorial de {num} é {fat}")
print(f"O duplo de {num} é {uetis.dobro(num)}  ")
print(f"E o triplo de {num} é {uetis.triplo(num)}  ")

#esta é a sintaxi mais recomendada
"""
# Aqui ja nã ha necessidade de chamar o modulo.e nome da função e cada acção...

from uetis import fatorial, dobro, triplo

num = int(input("Digite um valor:"))
fat = fatorial(num)
print(f"O fatorial de {num} é {fat}")
print(f"O duplo de {num} é {dobro(num)}  ")
print(f"E o triplo de {num} é {triplo(num)}  ")