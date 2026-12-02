def aumento(sal1):
    return sal1 * 0.15


sal1 = float(input("Digite o sálario atual: "))

print(f"\nSalario com aumento de 15%: {aumento(sal1) + sal1:.2f}")