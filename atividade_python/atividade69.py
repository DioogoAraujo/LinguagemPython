def imprimir_tabuleiro(tab):
    print()
    print(f" {tab[0]} | {tab[1]} | {tab[2]}")
    print("---+---+---")
    print(f" {tab[3]} | {tab[4]} | {tab[5]}")
    print("---+---+---")
    print(f" {tab[6]} | {tab[7]} | {tab[8]}")
    print()

def verificar_vencedor(tab):
    combinacoes = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in combinacoes:
        if tab[a] == tab[b] == tab[c]:
            return tab[a]
    return None

def jogo():
    while True:
        tabuleiro = [str(i) for i in range(1, 10)]
        jogador = "X"
        jogadas = 0
        imprimir_tabuleiro(tabuleiro)

        while True:
            try:
                pos = int(input(f"Jogador {jogador}, escolha uma posição (1-9): "))
                if pos < 1 or pos > 9:
                    print("Posição inválida")
                    continue
                idx = pos - 1
                if tabuleiro[idx] in ["X", "O"]:
                    print("Posição já ocupada")
                    continue
                tabuleiro[idx] = jogador
                jogadas += 1
                imprimir_tabuleiro(tabuleiro)

                vencedor = verificar_vencedor(tabuleiro)
                if vencedor:
                    print(f"Jogador {vencedor} venceu")
                    break
                elif jogadas == 9:
                    print("Empate")
                    break

                jogador = "O" if jogador == "X" else "X"
            except ValueError:
                print("Entrada inválida")

        reiniciar = input("Deseja jogar novamente? (s/n): ").strip().lower()
        if reiniciar != "s":
            print("Encerrando o jogo")
            break

jogo()