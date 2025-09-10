cadastros = []

def listar():
    if not cadastros:
        print("Nenhum cadastro")
    else:
        for i, nome in enumerate(cadastros, start=1):
            print(f"{i}. {nome}")

while True:
    print("\nMenu")
    print("1 - Cadastrar nome")
    print("2 - Atualizar nome")
    print("3 - Excluir nome")
    print("4 - Listar todos")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        nome = input("Digite o nome para cadastrar: ").strip()
        if nome:
            cadastros.append(nome)
            print("Nome cadastrado com sucesso")
        else:
            print("Nome inválido")
    elif opcao == "2":
        listar()
        if cadastros:
            try:
                idx = int(input("Digite o número do item a atualizar: "))
                if 1 <= idx <= len(cadastros):
                    novo = input("Digite o novo nome: ").strip()
                    if novo:
                        cadastros[idx - 1] = novo
                        print("Nome atualizado com sucesso")
                    else:
                        print("Nome inválido")
                else:
                    print("Índice inválido")
            except ValueError:
                print("Entrada inválida")
    elif opcao == "3":
        listar()
        if cadastros:
            try:
                idx = int(input("Digite o número do item a excluir: "))
                if 1 <= idx <= len(cadastros):
                    removido = cadastros.pop(idx - 1)
                    print(f"Nome '{removido}' excluído com sucesso")
                else:
                    print("Índice inválido")
            except ValueError:
                print("Entrada inválida")
    elif opcao == "4":
        listar()
    else:
        print("Opção não reconhecida")

    continuar = input("Deseja realizar outra operação? (s/n): ").strip().lower()
    if continuar != "s":
        print("Encerrando o aplicativo")
        break