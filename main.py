produto1 = input("Digite o nome do produto:")
valor1 = float(input("Digite o valor do produto: "))
quantidade1 = int(input("Digite a quantidade: "))

produto2 = input("Digite o nome do produto2:")
valor2 = float(input("Digite o valor do produto: "))
quantidade2 = int(input("Digite a quantidade: "))

produto3 = input("Digite o nome do produto3:")
valor3 = float(input("Digite o valor do produto: "))
quantidade3 = int(input("Digite a quantidade: "))

valt1 = (quantidade1 * valor1)
valt2 = (quantidade2 * valor2)
valt3 = (quantidade3 * valor3)

valt = (valt1 + valt2 + valt3)

print(f"O valor final da compra e {valt}")