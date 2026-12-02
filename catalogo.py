def listar_produtos(produtos):

    if not produtos:
        print("Nenhum produto encontrado.")
        return

    print(f"{'Codigo':<8} {'Nome':<35} {'Categoria':<25} {'Preço':>8} {'Stock':>6}")
    print("-" * 86)

    for codigo, info in produtos.items():
        print(f"{codigo:<8} {info['nome']:<35} {info['categoria']:<25} {info['preco']:>7.2f}€ {info['stock']:>6}")


def consultar_catalogo(produtos):

    while True:

        print("\n--- CONSULTAR CATÁLOGO ---")
        print("1 - Ver todos os produtos")
        print("2 - Filtrar por categoria")
        print("3 - Filtrar por nome")
        print("4 - Filtrar por preço máximo")
        print("5 - Ver apenas produtos com stock disponível")   
        print("0 - Voltar")

        escolha = input("Escolha uma das opções: ").strip()

        if escolha == "1":
            listar_produtos(produtos)

        elif escolha == "2":
            filtrar_por_categoria(produtos)

        elif escolha == "3":
            filtrar_por_nomes(produtos)

        elif escolha == "4":
            filtrar_por_preco(produtos)

        elif escolha == "5":
            filtrar_com_stock(produtos)


        elif escolha == "0":
            return
        
        else:
            print("Opção inválida! Tente novamente. ")


def filtrar_por_categoria(produtos):

    categoria = input("Qual a categoria: ").strip()

    filtrados = {}

    for codigo, info in produtos.items():
        if info['categoria'].lower() == categoria.lower():
            filtrados[codigo] = info


    if filtrados:
        listar_produtos(filtrados)


    else:
        print("Não foi encontrado produto nenhum nessa categoria.")


def filtrar_por_nomes(produtos):

    filtrados = {}

    nome = input("Introduza o nome (ou parte do nome) do produto: ").strip()

    for codigo, info in produtos.items():
        if nome.lower() in info['nome'].lower():
            filtrados[codigo] = info

    if filtrados:
        listar_produtos(filtrados)

    else:
        print(f"Nenhum produto encontrado com '{nome}' no nome.")


def filtrar_por_preco(produtos):

    filtrados = {}

    try:
        preco_max = float(input("Preço Máximo (€): ").strip().replace(",", "."))

    except ValueError:
        print("Valor inválido! Introduza um número (ex: 2.50).")
        return

    if preco_max < 0:
        print("O preço não pode ser negativo")
        return

    for codigo, info in produtos.items():
        if info['preco'] <= preco_max:
            filtrados[codigo] = info

    if filtrados:
        listar_produtos(filtrados)

    else:
        print(f"Nenhum produto encontrado até {preco_max:.2f}€.")


def filtrar_com_stock(produtos):

    filtrados = {}

    for codigo, info in produtos.items():
        if info['stock'] > 0:
            filtrados[codigo] = info

    if filtrados:
        listar_produtos(filtrados)

    else:
        print("Não existem Produtos com stock disponível de momento.")

    





