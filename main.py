import random

senha = random.randint(1, 20)
tentativas = 0

print("Pensei num numero de 1 a 20, Tente adivinhar!")

while True:
    palpite = int(input("\nSeu palpite: "))
    tentativas += 1

    if palpite == senha:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif palpite < senha:
        print("Muito baixo Tente um numero maior!")
    else:
        print("Muito alto! Tenta um numero menor!")

if tentativas <= 3:
    print("Execelente, você é muito bom")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi dificil hein!")