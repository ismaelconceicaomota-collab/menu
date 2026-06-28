while True:

    print("\n===== OUVIDORIA =====")
    print("1 - Reclamações")
    print("2 - Sugestões")
    print("3 - Elogios")
    print("4 - Denúncias")
    print("5 - Relatórios")
    print("6 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))

    except ValueError:
        print("Digite apenas números!")
        continue

    if opcao == 1:
        print("Abrindo módulo de Reclamações...")

    elif opcao == 2:
        print("Abrindo módulo de Sugestões...")

    elif opcao == 3:
        print("Abrindo módulo de Elogios...")

    elif opcao == 4:
        print("Abrindo módulo de Denúncias...")

    elif opcao == 5:
        print("Abrindo módulo de Relatórios...")

    elif opcao == 6:
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")