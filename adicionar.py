def add(produtos, carrinho):
    codigo = input("Qual é o produto que deseja adicionar ao carrinho (codigo)?")
    if codigo not in produtos:
        print("Esse produto não esta no catálogo")
        return
    
    quantidade_texto = input("Quantas embalagens quer adicionar? ")
    if not quantidade_texto.isdigit():
        print("Erro: a quantidade tem de ser um número inteiro positivo.")
        return

    quantidade = int(quantidade_texto)
    if quantidade == 0:
        print("Erro: a quantidade tem de ser maior que zero.")
        return

    ja_no_carrinho = carrinho.get(codigo, 0)
    pedido = ja_no_carrinho + quantidade


    if pedido > produtos[codigo]["stock"]:
        print(f"Só ha {produtos[codigo]["stock"]} de {produtos[codigo]["nome"]} no stock")
        return

    carrinho[codigo] = pedido
    print(f"Adicionou {quantidade} x {produtos[codigo]["nome"]}")










