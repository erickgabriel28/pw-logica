aluno = input("Digite seu nome: "))
nota =  float(input("DIgite sua nota: "))
print(f"O nome e: {nome} e a nota foi: {nota}")
def situacao(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"
    
print(situacao(8.5))
print(situacao(6.0))
print(situacao(3.0))

nome = input("Digite seu nome: ")
nota =  float(input("DIgite sua nota: "))
print(f"O nome e: {nome} e a nota foi: {nota}")
print(situacao{nota})