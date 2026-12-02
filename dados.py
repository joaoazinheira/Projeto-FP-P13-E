def carregar_produtos(nome_ficheiro):
    produtos = {}

    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
            ficheiro.readline()
            for linha in ficheiro:
                linha = linha.strip()
                if not linha:
                    continue
                codigo, nome, categoria, preco, stock = linha.split("\t")

                produtos[codigo] = {
                    "nome": nome,
                    "categoria": categoria,
                    "preco": float(preco),
                    "stock": int(stock)
                }

    except FileNotFoundError:
        print(f"Erro: o ficheiro '{nome_ficheiro}' não foi encontrado.")
        return None
    except ValueError:
        print(f"Erro: o ficheiro '{nome_ficheiro}' tem um formato inválido.")
        return None

    return produtos


def guardar_produtos(produtos, nome_ficheiro):
    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as f:
            f.write("Codigo\tNome\tCategoria\tPreco\tStock\n")
            for codigo, info in produtos.items():
                f.write(
                    f"{codigo}\t{info['nome']}\t{info['categoria']}\t"
                    f"{info['preco']:.2f}\t{info['stock']}\n"
                )
        print(f"Stock guardado com sucesso em '{nome_ficheiro}'.")
        return True

    except OSError:
        print(f"Erro: não foi possível guardar o ficheiro '{nome_ficheiro}'.")
        return False