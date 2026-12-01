def somar(a, b):       
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

print("===== CALCULADORA =====")
print("1 - Somar")
print("2 - subtrair")
print("3 - multplicar")
print("4 - dividir")

opcao = input("Escolha a operação: ")
a = float(input("Digite o numero :"))
b = float(input("Digite o segundo numero: "))

if opcao == "1":
    print(f"Resultado: {somar(a, b)}")
elif opcao == "2":
    print(f"Resultado: {subtrair(a, b)}")
elif opcao == "3":
    print(f"Resultado: {multiplicar(a, b)}")
elif opcao == "4":
    resultado = dividir(a, b)
    if resultado is None:
        print("Erro divisao por zero!")
    else:
        print(f"Resultado {resultado}")
else:
    print("Opção invalida!")