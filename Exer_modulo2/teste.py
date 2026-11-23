import moedas
p = float(input("Digite o Preço AKz:"))
print(f" A metade de {moedas.moeda(p)} é {moedas.moeda(moedas.metade(p))}")
print(f" O dobro de {moedas.moeda(p)} é {moedas.moeda(moedas.dobro(p))}")
print(f" O seu aumento de 10% é {moedas.moeda(moedas.aumentar(p, 10))}")
print(f" O seu desconto em 10% é {moedas.moeda(moedas.diminuir(p, 10))}")
