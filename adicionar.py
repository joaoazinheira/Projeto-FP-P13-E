
def add(produtos, carrinho):
    codigo = input("Qual é o produto que deseja adicionar ao carrinho (codigo)? ").strip()
    if codigo not in produtos:
        print("Esse produto não esta no catálogo")
        return
    
    quantidade_texto = input("Quantas unidades deseja adicionar? ").strip()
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





def remove(produtos, carrinho):
    if not carrinho:
        print("O carrinho está vazio. Não há produtos para remover.")
        return

    ver_carrinho(produtos, carrinho)

    codigo = input("\nQual é o código do produto que deseja remover? ").strip()
    if codigo not in carrinho:
        print("Esse produto não está no carrinho.")
        return

    qtd_atual = carrinho[codigo]
    nome = produtos[codigo]["nome"] if codigo in produtos else f"Código {codigo}"

    print(f"Tem {qtd_atual} unidade(s) de '{nome}' no carrinho.")
    print("Deixe em branco e prima Enter para remover todas as unidades.")
    qtd_texto = input("Quantas unidades deseja remover? ").strip()

    if qtd_texto == "":
        del carrinho[codigo]
        print(f"Removidas todas as unidades de '{nome}' do carrinho.")
        return


    if not qtd_texto.isdigit():
        print("Erro: a quantidade tem de ser um número inteiro positivo.")
        return
    
    qtd_remover = int(qtd_texto)
    if qtd_remover <= 0:
        print("Erro: a quantidade tem de ser maior que zero.")
        return    


    if qtd_remover >= qtd_atual:
        del carrinho[codigo]
        print(f"Removeu todas as unidades ({qtd_atual}) de '{nome}' do carrinho.")
    else:
        carrinho[codigo] = qtd_atual - qtd_remover
        print(f"Removeu {qtd_remover} unidades de '{nome}'. Restam {carrinho[codigo]} no carrinho.")






def calcular_desconto(preco_unitario, quantidade):
    subtotal = preco_unitario * quantidade
    desconto = subtotal * 0.10 if quantidade >= 5 else 0.0
    return subtotal, desconto, subtotal - desconto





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

        calculo = calcular_desconto(preco, quantidade)
        desconto = calculo[1]
        subtotal = calculo[2]
        total += subtotal
        


        if desconto == 0:
            print(f"-({codigo}) {nome} | Qtd: {quantidade} | Preço unit.: {preco:.2f}€ | Subtotal: {subtotal:.2f}€")
        else:
            print(f"-({codigo}) {nome} | Qtd: {quantidade} | Preço unit.: {preco:.2f}€ | Subtotal: {subtotal:.2f}€ (desconto total de {desconto:.2f}€)")


    print("-" * 40)
    print(f"Total a pagar: {total:.2f} €")












