

def listar_produtos(produtos):

    if not produtos:
        print("Nenhum produto encontrado.")

    print(f"{'Codigo':<8} {'Nome':<35} {'Categoria':<25} {'Preço':>8} {'Stock':>6}")
    print("-" * 86)

    for codigo, info in produtos.items():
        print(f"{codigo:<8} {info['nome']:<35} {info['categoria']:<25} {info['preco']:>7.2f}€ {info['stock']:>6}")


def consultar_catalogo(produtos):

    while True:

        print("\n--- CONSULTAR CATÁLOGO ---")
        print("1 - Ver todos os produtos")
        print("2 - Filtrar por categoria")
        print("3 - Filtrar por nomes")
        print("0 - Voltar")

        escolha = input("Escolha uma das opções: ")

        if escolha == "1":
            listar_produtos(produtos)

        elif escolha == "2":
            filtrar_por_categoria(produtos)

        elif escolha == "3":
            filtrar_por_nomes(produtos)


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





