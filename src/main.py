from tabuleiro import (
    criar_tabuleiro, mostrar_tabuleiro,
    posicionar_navios_aleatorio, realizar_tiro, frota_afundada, TAMANHO
)
from ia import AdversarioIA

def obter_coordenadas_jogador():
    """Pede e valida as coordenadas introduzidas pelo utilizador."""
    while True:
        try:
            entrada = input("Introduza linha e coluna separadas por espaço (ex: 3 4): ")
            partes = entrada.strip().split()
            if len(partes) != 2:
                raise ValueError("Deve introduzir exatamente dois números.")
            linha, coluna = int(partes[0]), int(partes[1])
            if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
                raise ValueError(f"Coordenadas devem estar entre 0 e {TAMANHO - 1}.")
            return linha, coluna
        except ValueError as e:
            print(f"Entrada inválida: {e} Tente novamente.")

def jogar():
    print("=== 🚢 BATALHA NAVAL ===")
    tab_jogador = criar_tabuleiro()
    tab_computador = criar_tabuleiro()

    posicionar_navios_aleatorio(tab_jogador)
    posicionar_navios_aleatorio(tab_computador)
    ia = AdversarioIA()

    while True:
        print("\n--- O Teu Tabuleiro ---")
        mostrar_tabuleiro(tab_jogador)
        print("\n--- Tabuleiro do Computador ---")
        mostrar_tabuleiro(tab_computador, ocultar_navios=True)

        # Turno do Jogador
        print("\n[A tua vez]")
        while True:
            l, c = obter_coordenadas_jogador()
            res = realizar_tiro(tab_computador, l, c)
            if res == "repetido":
                print("Já disparaste para essa posição! Escolhe outra.")
            else:
                print("💥 ACERTASTE num navio!" if res == "acerto" else "🌊 Água!")
                break

        if frota_afundada(tab_computador):
            print("\n🎉 PARABÉNS! Afundaste toda a frota inimiga!")
            break

        # Turno da IA
        print("\n[Vez do Computador]")
        l_ia, c_ia = ia.escolher_jogada()
        res_ia = realizar_tiro(tab_jogador, l_ia, c_ia)
        print(f"O computador disparou em ({l_ia}, {c_ia}): " + ("💥 ACERTOU!" if res_ia == "acerto" else "🌊 Água!"))
        if res_ia == "acerto":
            ia.registar_acerto(l_ia, c_ia)

        if frota_afundada(tab_jogador):
            print("\n💀 DERROTA! O computador destruiu a tua frota.")
            break

if __name__ == "__main__":
    jogar()
