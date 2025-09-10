combustivel = input("Digite o tipo de combustível (gasolina, etanol ou diesel): ").lower()
precos = {"gasolina": 5.79, "etanol": 4.39, "diesel": 6.09}

if combustivel in precos:
    print(f"O preço do {combustivel} é R$ {precos[combustivel]:.2f} por litro")
else:
    print("Tipo de combustível inválido")
