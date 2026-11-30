num1 = float(input("Primeiro numero: "))
operacao = input("Operação (+, -, *, /): ")
num2 = float(input("Segundo numero: "))

match operacao:
    case "+":
        print(f"Resultado: {num1 + num2}")
    case "-":
        print(f"Resultado: {num1 - num2}")
    case "*":
        print(f"Resultado: {num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else:
            print("Erro: divisao por zero! ")
    case _:
        print("operação invalida:")
