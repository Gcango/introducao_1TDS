
meu_nome = input("Qual é o teu nome? ")
minha_idade = int(input("Qual é a tua idade? "))


nome_colega = input("Qual é o nome do teu colega? ")
idade_colega = int(input("Qual é a idade do teu colega? "))


print(f"\nOlá, {meu_nome}! Bem-vindo(a) ao mundo da Inteligência Artificial.")
print(f"Olá, {nome_colega}! Bem-vindo(a) ao mundo da Inteligência Artificial.")


soma_idades = minha_idade + idade_colega
media_idades = soma_idades / 2


print("\n--- RESULTADOS ---")
print(f"A soma das idades é: {soma_idades} anos.")
print(f"A média das idades é: {media_idades} anos.")