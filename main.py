frase = input("Digite uma frase: ")

palavras = frase.lower().split()
contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavras] += 1
    else:
        contagem[palavra] = 1

for palavra, quantidade in contagem.items():
    print(f"{palavra}: {quantidade}")