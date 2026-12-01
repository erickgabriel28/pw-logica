agenda = {}

agenda["Ana"]      = "51 99999-9999"
agenda["Bruno"]    = "51 99999-9999"
agenda["carla"]    = "51 99999-9999"

print("Telefone de ana: ", agenda["Ana"])
print("Telefone do diego: ", agenda.get("Diego", "Não cadastrado"))

agenda["Bruno"] = "51 99999-9999"

del agenda["Carla"]

print("\n======= AGENDA ======")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana esta na agenda.")