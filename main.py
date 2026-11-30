perguntas = [
    "Capital do Brasil"
    "Capital do Argentina"
    "Capital do Japao"
    "Capital do França"
    "Capital do Alemanha"
]

respostas = ["Brasilia", "Buenos aires", "Toquio", "Paris", "Berlin"]

acertos = 0

print("=== QUIZ DE CAPITAIS ===")

for i in range(len(perguntas)):
    respostas = input(f"{i + 1}. {perguntas[i]}?")

    if respostas.lower().strip() == respostas[i]:
        print("Correto")
        acertos += 1
    else:
        print(F"Errado! Era {respostas[i].title()}")

print(f"\nVocê acertou {acertos} de {len(perguntas)}")
nota = acertos / len(perguntas) * 10
print(f"Nota: {nota:.1f}")

if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")