import moedas
p = float(input("Digite o Preço AKz:"))
print(f" A metade de Akz:{p} é Akz->{moedas.metade(p)}")
print(f" O dobro de Akz:{p} é Akz->{moedas.dobro(p)} ")
print(f" O seu aumento de 10% é Akz->{moedas.aumentar(p, 10)} ")
print(f" O seu desconto em 10% é Akz->{moedas.diminuir(p, 10)} ")
