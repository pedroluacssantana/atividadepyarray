fila = []

clientes_atendidos = 0

while True:

    print("\n Restaurante aberto")
    print("1 - Novo cliente")
    print("2 - Próximo cliente")
    print("3 - Desistência")
    print("4 - Fila")
    print("5 - Fechar ")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:

        nome = input("Nome do cliente: ")

        if nome in fila:
            print("Cliente já está na fila!")

        else:
            fila.append(nome)
            print("Cliente adicionado na fila!")

    elif opcao == 2:

        if len(fila) == 0:
            print("Não tem ninguém esperando.")

        else:
            cliente = fila.pop(0)
            clientes_atendidos = clientes_atendidos + 1

            print("Chamando cliente:", cliente)
    elif opcao == 3:

        nome = input("Nome do cliente que desistiu: ")

        if nome in fila:
            fila.remove(nome)
            print("Cliente removido da fila.")

        else:
            print("Cliente não foi encontrado.")
    elif opcao == 4:
        if len(fila) == 0:
            print("Não tem clientes na espera.")
        else:
            print("\nFila de espera:")
            for i in range(len(fila)):
                print(i + 1, "-", fila[i])
    elif opcao == 5:
        print("\n Restaurante fechado")
        print("Clientes que ficaram esperando:", len(fila))
        if len(fila) > 0:
            print("Lista de clientes que restam:")
            for i in range(len(fila)):
                print("-", fila[i])
        print("Clientes atendidos:", clientes_atendidos)
        break
    else:
        print("Opção inválida!")