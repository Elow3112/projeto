from tabuleiro import (
    criar_tabuleiro, mostrar_tabuleiro,
    posicionar_navios_aleatorio, realizar_tiro, frota_afundada, TAMANHO
)
from ia import AdversarioIA

def obter_coordenadas_jogador():
    """
    Pede e valida as coordenadas introduzidas pelo utilizador na consola.
    Inclui tratamento de exceções (try/except) para evitar que o programa 
    fique com erros caso o utilizador insira letras ou valores inválidos.
    """
    while True:
        try:
            entrada = input("Introduza linha e coluna separadas por espaço (ex: 3 4): ")
            partes = entrada.strip().split()
            
            # Valida se o utilizador introduziu exatamente dois valores
            if len(partes) != 2:
                raise ValueError("Deve introduzir exatamente dois números.")
            
            linha, coluna = int(partes[0]), int(partes[1])
            
            # Valida se os números estão dentro dos limites permitidos da grelha
            if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
                raise ValueError(f"Coordenadas devem estar entre 0 e {TAMANHO - 1}.")
            
            return linha, coluna
            
        except ValueError as e:
            # Captura o erro e avisa o utilizador sem fechar o programa (Requisito obrigatório)
            print(f"⚠️ Entrada inválida: {e} Tente novamente.")

def jogar():
    """
    Função principal que controla o ciclo de jogo (loop do jogo) 
    entre o jogador humano e o adversário computacional.
    """
    print("=== 🚢 BATALHA NAVAL ===")
    
    # Inicializa os tabuleiros e posiciona os navios automaticamente
    tab_jogador = criar_tabuleiro()
    tab_computador = criar_tabuleiro()

    posicionar_navios_aleatorio(tab_jogador)
    posicionar_navios_aleatorio(tab_computador)
    
    # Inicializa a Inteligência Artificial do computador
    ia = AdversarioIA()

    # Ciclo principal do jogo
    while True:
        print("\n--- O Teu Tabuleiro ---")
        mostrar_tabuleiro(tab_jogador)
        
        print("\n--- Tabuleiro do Computador ---")
        mostrar_tabuleiro(tab_computador, ocultar_navios=True)

        # --- TURNO DO JOGADOR ---
        print("\n[A tua vez de jogar]")
        while True:
            l, c = obter_coordenadas_jogador()
            res = realizar_tiro(tab_computador, l, c)
            if res == "repetido":
                print("⚠️ Já disparaste para essa posição! Escolhe outra.")
            else:
                print("💥 ACERTASTE num navio inimigo!" if res == "acerto" else "🌊 Água!")
                break

        # Verifica se o jogador destruiu todos os navios do computador
        if frota_afundada(tab_computador):
            print("\n🎉 PARABÉNS! Afundaste toda a frota inimiga e venceste o jogo!")
            break

        # --- TURNO DO COMPUTADOR (IA) ---
        print("\n[Vez do Computador]")
        l_ia, c_ia = ia.escolher_jogada()
        res_ia = realizar_tiro(tab_jogador, l_ia, c_ia)
        
        print(f"O computador disparou em ({l_ia}, {c_ia}): " + ("💥 O computador ACERTOU no teu navio!" if res_ia == "acerto" else "🌊 O computador falhou (Água)."))
        
        # Se o computador acertar, ativa a lógica de caça da IA
        if res_ia == "acerto":
            ia.registar_acerto(l_ia, c_ia)

        # Verifica se o computador destruiu todos os navios do jogador
        if frota_afundada(tab_jogador):
            print("\n💀 DERROTA! O computador destruiu a tua frota toda.")
            break

# Garante que o jogo corre apenas quando o script é executado diretamente
if __name__ == "__main__":
    jogar()
