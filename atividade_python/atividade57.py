import random

secreto = random.randint(1, 10)
while True:
    palpite = int(input("Adivinhe o número de 1 a 10: "))
    if palpite == secreto:
        print("Você acertou")
        break
    elif palpite < secreto:
        print("Muito baixo, tente novamente")
    else:
        print("Muito alto, tente novamente")
