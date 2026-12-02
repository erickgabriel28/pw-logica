num1 = float(input("Digite um valor: "))
num2 = float(input("Digite um segundo valor: "))

soma = num1 + num2
subt = num1 - num2
mult = num1 * num2
div = num1 / num2

print(f"\nO resultado da soma e {soma}")
print(f"\nO resultado da subtração e {subt}")
print(f"\nO resultado da multiplicação e {mult}")

if num2 != 0:
    div = num1 / num2
    print(f"O resultado da divsao e: {div} ")
else:
    print("Divisao: Nao e possivel com zero")