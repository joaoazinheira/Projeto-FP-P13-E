def add(produtos, carrinho):
    codigo = input("Qual é o produto que deseja adicionar ao carrinho (codigo)?").strip()
    if codigo not in produtos:
        print("Esse produto não esta no catálogo")
        return
    
    quantidade_texto = input("Quantas embalagens quer adicionar? ").strip()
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
        print(f"Só ha {produtos[codigo]['stock']} de {produtos[codigo]['nome']} no stock")
        return

    carrinho[codigo] = pedido
    print(f"Adicionou {quantidade} x {produtos[codigo]['nome']}")



def ver_carrinho(produtos, carrinho):
    print("\n=== CARRINHO DE COMPRAS ===")

    if not carrinho:
        print("O carrinho está vazio.")
        return

    total = 0.0

    for codigo, quantidade in carrinho.items():
        if codigo not in produtos:
            print(f"- Código {codigo}: produto indisponível no catálogo (Qtd: {quantidade})")
            continue

        produto = produtos[codigo]
        nome = produto["nome"]
        preco = float(produto.get("preco", 0.0))
        subtotal = preco * quantidade

        desconto = 0.0 
        if quantidade >= 5:
            desconto = subtotal * 0.10
            subtotal -= desconto

        total += subtotal


        if desconto == 0:
            print(f"- {nome} | Qtd: {quantidade} | Preço unit.: {preco:.2f}€ | Subtotal: {subtotal:.2f}€")
        else:
            print(f"- {nome} | Qtd: {quantidade} | Preço unit.: {preco:.2f}€ | Subtotal: {subtotal:.2f}€ (desconto total de {desconto:.2f}€)")


    print("-" * 40)
    print(f"Total a pagar: {total:.2f} €")









