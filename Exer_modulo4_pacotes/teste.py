from utilidadecv import moedas,dados


p = dados.leiaDinheiro("Digite o Preço Akz: ")
#p = float(input("Digite o Preço AKz:"))
moedas.triplo(p)

print(f" A metade de {moedas.moeda(p)} é {moedas.metade(p, True)}")
print(f" O dobro de {moedas.moeda(p)} é {moedas.dobro(p, True)}")
print(f" O seu aumento de 10% é {moedas.aumentar(p, 10, True)}")
#print(f" O seu desconto em 10% é {moedas.diminuir(p, 10, True)}")
print(f"O triplo de {moedas.moeda(p)} é {moedas.triplo(p)}")
