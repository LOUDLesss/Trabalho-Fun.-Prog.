# ============================================
#   SISTEMA DE GERENCIAMENTO DE COLEÇÃO
# ============================================

from colecao import *

def main():
    exibir_menu()
    while True:
        opcao = input("Escolha uma opção: ").strip() # metodo de formatar string para retirar os espaços em branco

        if opcao == "1":
            inicializar_colecao()
        elif opcao == "2":
            adicionar_item()
        elif opcao == "3":
            remover_item()
        elif opcao == "4":
            buscar_item()
        elif opcao == "5":
            listar_colecao()
        elif opcao == "6":
            print("\n Encesrrando o sistema. Até logo!\n")
            break
        else:
            print(" Opção inválida. Escolha entre 1 e 6.")


if __name__ == "__main__":
    main()