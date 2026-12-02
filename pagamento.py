from adicionar import calcular_desconto 


def pagamento(produtos, carrinho):
    if not carrinho:
        print("O carrinho está vazio, nao há nada para pagar")
        return

    por_categoria = {}
    for codigo, quantidade in carrinho.items():
        categoria = produtos[codigo]["categoria"]
        por_categoria.setdefault(categoria, []).append((codigo, quantidade))

    print("\n" + "="*62)
    print("FATURA".center(62))
    print("="*62)

    total = 0.0

    for categoria, itens in por_categoria.items():
        print("\n" + categoria)
        print(f"{'Produto':<25}{'Qtd':>5}{'Preço un.':>12}{'Desconto':>10}{'Subtotal':>10}")

        subtotal_categoria = 0.0
        for codigo, quantidade in itens:
            produto = produtos[codigo]
            preco = produto["preco"]

            calculo = calcular_desconto(preco, quantidade)
            desconto = calculo[1]
            subtotal = calculo[2]
            subtotal_categoria += subtotal
            total += subtotal

            if "stock" in produto:
                produto["stock"] = max(0, int(produto["stock"]) - quantidade)

            print(f"{produto['nome']:<25}{quantidade:>5}{preco:>12.2f}{desconto:>10.2f}{subtotal:>10.2f}")

        print(f"{'Subtotal categoria:':<52}{subtotal_categoria:>10.2f}")

    print("\n" + "=" * 62)
    print(f"{'TOTAL A PAGAR:':<52}{total:>10.2f} €")
    print("=" * 62)

    carrinho.clear()
    print("\nPagamento concluído. O carrinho foi limpo para a próxima compra.")
    


