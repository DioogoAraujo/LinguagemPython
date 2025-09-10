def imprimir_tabuleiro(tab):
    print()
    print(f" {tab[0]} | {tab[1]} | {tab[2]}")
    print("---+---+---")
    print(f" {tab[3]} | {tab[4]} | {tab[5]}")
    print("---+---+---")
    print(f" {tab[6]} | {tab[7]} | {tab[8]}")
    print()

def vencedor(tab, simbolo):
    linhas = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    return any(tab[a] == tab[b] == tab[c] == simbolo for a, b, c in linhas)

def jogo_da_velha():
    tabuleiro = [str(i) for i in range(1, 10)]
    jogador = "X"
    print("Bem-vindo ao Jogo da Velha")
    imprimir_tabuleiro(tabuleiro)

    while True:
        try:
            pos = int(input(f"Jogador {jogador}, escolha uma posição (1-9): "))
            if pos < 1 or pos > 9:
                print("Posição inválida, tente novamente")
                continue
            idx = pos - 1
            if tabuleiro[idx] in ["X", "O"]:
                print("Posição já ocupada, tente outra")
                continue
            tabuleiro[idx] = jogador
            imprimir_tabuleiro(tabuleiro)

            if vencedor(tabuleiro, jogador):
                print(f"Jogador {jogador} venceu")
                break

            jogador = "O" if jogador == "X" else "X"
        except ValueError:
            print("Entrada inválida, digite um número de 1 a 9")

if __name__ == "__main__":
    jogo_da_velha()