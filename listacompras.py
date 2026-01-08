lista_compras = []

while True:

    print("\nMenu:")
    print("1 - Adicionar item à lista")
    print("2 - Remover item da lista")
    print("3 - Exibir item da lista")
    print("4 - Sair")


    opc = int(input("Escolha uma opção: "))

    if opc == 1:

        item = input("Digite o item que deseja adicionar: ")

        lista_compras.append(item)

        print("Item adicionado à lista")

    elif opc == 2:

        if len(lista_compras) == 0:
            print("A lista está vazia")

        else:
            item = input("Digite o item que deseja remover da lista: ")

            if item in lista_compras:

                lista_compras.remove(item) 
                print("Item removido")

            else: 
                print("O item não está na lista")

    
    elif opc == 3:

        print("Lista de compras")

        for item in lista_compras:

            print("- ", item)


    elif opc == 4:
        print("Saindo...")

        break


    else:

        print("Opção inválida. Escolha uma opção válida")
