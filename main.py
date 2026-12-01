def adicionar_produtos(estoque, nome, preco, quantidade):
    estoque[nome] = {"preco": preco, "quantidade": quantidade}

def vender(estoque, nome,  qtd):
    if nome not in estoque:
        print(f"{nome} Não esxite no estoque!")
        return False
    if estoque[nome]["quantidade"] < qtd:
        print(f"Estoque insulficiente de {nome}!")
        return False
    estoque[nome]["quantidade"]-= qtd
    return True

def listar(estoque):
    for nome, dados in estoque.items():
        print(f"{nome}: R$ {dados['preco']:.2f} | qtd {dados['quantidade']}")
    
loja = {}

adicionar_produtos(loja, "Mouse", 50.0, 4)
adicionar_produtos(loja, "Teclado", 150.0, 3)

vender(loja, "mouse", 4)
vender(loja, "Teclado", 5)
vender(loja, "Monitor", 1)

listar(loja)

