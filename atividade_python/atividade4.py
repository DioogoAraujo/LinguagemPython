# Dicionário com códigos ANSI para cores
cores = {
    "vermelho": "\033[31m",
    "verde": "\033[32m",
    "azul": "\033[34m"
}

# Código para resetar a cor no terminal
reset = "\033[0m"

# Solicita a cor ao usuário
cor = input("Digite uma cor (vermelho, verde, azul): ").strip().lower()

# Verifica se a cor existe no dicionário
if cor in cores:
    print(f"{cores[cor]}Você escolheu {cor}!{reset}")
else:
    print("Cor não reconhecida. Tente novamente com vermelho, verde ou azul")
