while True:
    palavra = input('Digite uma palavra (ou "sair" para encerrar): ').strip().lower()
    if palavra == "sair":
        print("Encerrando")
        break
    print(f"Você digitou: {palavra}")
