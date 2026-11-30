def carregar_produtos(nome_ficheiro):
    produtos= {}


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
        print(f"Erro: o ficheiro {nome_ficheiro} não foi encontrado")
        return None

    return produtos

if __name__ == "__main__":

    dados = carregar_produtos("produtos.txt")
    if dados is not None:
        print(f"Total de produtos carregados: {len(dados)}")
        print("Exemplo (1001):", dados["1001"])
    