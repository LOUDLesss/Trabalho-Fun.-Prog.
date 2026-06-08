from ast import main


vetor = []
inicializado = False


def inicializar_colecao():
    global vetor, inicializado
    vetor = []
    inicializado = True
    print(" Coleção inicializada.")
    return 
    
def adicionar_item():
    if not inicializado:
        print("  Coleção não inicializada. Use a opção 1 primeiro.")
        return
    lego = input("Digite o elemento a adicionar: ")
    try:
        ano = int(input("Digite o ano de lançamento: "))
        if ano >= 1949:
           vetor.append([lego, ano])
        else:
            print("Ano inválido. Digite um ano a partir de 1949.")
    except ValueError:
        print("Valor inválido. Digite um ano válido.")


def remover_item():
    if not inicializado:
        print("  Coleção não inicializada. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print("A coleção está vazia. Nada a remover.")
        return
    listar_colecao()
    try:
        posicao = int(input("Digite o índice do elemento a remover: "))
        if 0 <= posicao < len(vetor):
            lego_removido = vetor.pop(posicao)
            print(f" Elemento {lego_removido} removido. Coleção: {vetor}")
        else:
            print(f" Elemento {posicao} não encontrado na coleção.")
    except ValueError:
        print(" Valor inválido. Digite um número inteiro.")


def buscar_item():
    if not inicializado:
        print("  Coleção não inicializada. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print(" A coleção está vazio. Nada a buscar.")
        return
    listar_colecao()
    try:
        posicao = int(input("Digite o índice do lego a buscar: "))
        if 0 <= posicao < len(vetor):
            print(f" Elemento encontrado no índice {posicao}: {vetor[posicao]}")
        else:
            print(f" Índice {posicao} não encontrado na coleção.")
    except ValueError:
        print(" Valor inválido. Digite um número inteiro.")


def listar_colecao():
    if not inicializado:
        print(" Coleção não inicializada. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print(" A coleção está vazia.")
    else:
        print(f"\n Coleção ({len(vetor)} elementos):")
        print("  Índice | Nome do Lego e Ano de Lançamento")
        print("  -------+------------------------------------------------")
        for i, val in enumerate(vetor):
            print(f"    {i:3}  |  {val}")
    print()


def exibir_menu():
    print("\n" + "=" * 40)
    print("   SISTEMA DE GERENCIAMENTO DE COLEÇÕES")
    print("=" * 40)
    print("  1. Inicializar coleção")
    print("  2. Adicionar elemento à coleção")
    print("  3. Remover elemento da coleção")
    print("  4. Buscar elemento na coleção")
    print("  5. Listar a coleção")
    print("  6. Sair")
    print("=" * 40)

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