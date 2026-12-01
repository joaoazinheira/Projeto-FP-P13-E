

def listar_produtos(produtos):

    print(f"{'Codigo':<8} {'Nome':<35} {'Categoria':<25} {'Preço':>8} {'Stock':>6}")
    print("-" * 86)

    for codigo, info in produtos.items():
        print(f"{codigo:<8} {info['nome']:<35} {info['categoria']:<25} {info['preco']:>7.2f}€ {info['stock']:>6}")

