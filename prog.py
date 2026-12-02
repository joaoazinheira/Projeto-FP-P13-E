# GRUPO: P13E

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys
import dados
from catalogo import consultar_catalogo
from adicionar import add, ver_carrinho, remove
from pagamento import pagamento


def main():
    carrinho = {}

    if len(sys.argv) > 1:
        ficheiro_produtos = sys.argv[1]
    else:
        ficheiro_produtos = "produtos.txt"

    produtos = dados.carregar_produtos(ficheiro_produtos)
    if produtos is None:
        return

    while True:
        print("\n=== SUPERMERCADO ONLINE ===")
        print("1 - Consultar produtos")
        print("2 - Adicionar produto do carrinho")
        print("3 - Remover produto do carrinho")
        print("4 - Ver carrinho")
        print("5 - Pagar e emitir Fatura")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            consultar_catalogo(produtos)
        elif opcao == "2":
            add(produtos, carrinho)
        elif opcao == "3":
            remove(produtos, carrinho)            
        elif opcao == "4":
            ver_carrinho(produtos, carrinho)
        elif opcao == "5":
            pagamento(produtos, carrinho)
        elif opcao == "0":
            destino = input(
                f"Ficheiro para guardar o stock (Enter para '{ficheiro_produtos}'): "
            ).strip()
            if not destino:
                destino = ficheiro_produtos

            if dados.guardar_produtos(produtos, destino):
                print("A encerrar...")
                break
        else:
            print("Opção inválida! Tente novamente.")   


if __name__ == "__main__":
    main()