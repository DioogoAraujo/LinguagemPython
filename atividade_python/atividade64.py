import random

lista = [random.randint(1, 100) for _ in range(10)]
multiplos_de_3 = [x for x in lista if x % 3 == 0]
print("Lista:", lista)
print("Múltiplos de 3:", multiplos_de_3)
