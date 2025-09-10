numero = int(input("Digite um número de 1 a 3: "))

if numero == 1:
    print("Você digitou: um")
elif numero == 2:
    print("Você digitou: dois")
elif numero == 3:
    print("Você digitou: três")
else:
    print("Número inválido, tente de novo")
    numero = input("Digite um número de 1 a 3: ")