# Solicita dois números ao usuário
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# Verifica se ambos são pares
if num1 % 2 == 0 and num2 % 2 == 0:
    print("Ambos os números são pares!")
else:
    print("Ao menos um(1) dos números não é par")
