from ia import AdversarioIA
from persistencia import (
    carregar_jogo_json,
    guardar_jogo_json,
    registar_estatistica_csv,
    registar_evento_txt,
    registar_partida_bd,
)
from tabuleiro import (
    TAMANHO,
    criar_tabuleiro,
    frota_afundada,
    mostrar_tabuleiro,
    posicionar_navios_aleatorio,
    realizar_tiro,
)


def obter_acao_jogador():
    """
    Solicita ao jogador uma ação na consola:
    - 'g' (ou 'G') para guardar a partida em JSON e sair;
    - duas coordenadas inteiras ('linha coluna', ex: '3 4') para efetuar um disparo.
    Valida os dados e trata exceções (ValueError) para evitar erros em tempo de execução.
    """
    while True:
        try:
            entrada = input(
                "Introduza 'linha coluna' (ex: 3 4) ou 'g' para guardar e sair: "
            ).strip()

            # Verifica se o utilizador pediu para guardar e sair do jogo
            if entrada.lower() == "g":
                return ("guardar", None, None)

            # Divide a entrada pelos espaços e verifica se existem exatamente 2 valores
            partes = entrada.split()
            if len(partes) != 2:
                raise ValueError("Deve introduzir dois números ou 'g'.")

            # Converte os dois valores para inteiros (gera ValueError se não forem números)
            linha, coluna = int(partes[0]), int(partes[1])

            # Garante que as coordenadas estão dentro dos limites da grelha (0 a TAMANHO - 1)
            if not (0 <= linha < TAMANHO and 0 <= coluna < TAMANHO):
                raise ValueError(
                    f"Coordenadas devem estar entre 0 e {TAMANHO - 1}."
                )

            return ("tiro", linha, coluna)

        except ValueError as e:
            # Informa o motivo do erro e repete o pedido dentro do ciclo while
            print(f"⚠️ Entrada inválida: {e} Tente novamente.")


def jogar():
    """
    Função principal da aplicação:
    1. Permite retomar um jogo guardado ou iniciar um novo;
    2. Alterna os turnos entre o jogador humano e o adversário computacional (IA);
    3. Regista eventos em TXT, guarda estado em JSON e grava o resultado final em CSV.
    """
    print("=== 🚢 BATALHA NAVAL ===")
    tiros_jogador = 0
    ia = AdversarioIA()
    jogo_retomado = False

    # Verifica se existe uma partida guardada anteriormente no ficheiro JSON
    dados_guardados = carregar_jogo_json()
    if dados_guardados is not None:
        resp = input("Foi encontrado um jogo guardado. Deseja continuar? (s/n): ").strip().lower()
        if resp == "s":
            tab_jogador, tab_computador, jogadas_ia, alvos_ia, tiros_jogador = dados_guardados
            ia.jogadas_feitas = jogadas_ia
            ia.alvos_prioritarios = alvos_ia
            jogo_retomado = True
            registar_evento_txt("Partida retomada a partir do ficheiro JSON.")

    # Se não retomou uma partida anterior, cria tabuleiros novos e posiciona as frotas
    if not jogo_retomado:
        tab_jogador = criar_tabuleiro()
        tab_computador = criar_tabuleiro()
        posicionar_navios_aleatorio(tab_jogador)
        posicionar_navios_aleatorio(tab_computador)
        registar_evento_txt("Nova partida iniciada.")

    # Ciclo principal do jogo (executa até haver um vencedor ou o jogador guardar/sair)
    while True:
        # Mostra o tabuleiro do jogador com os seus navios e o do computador oculto
        print("\n--- O Teu Tabuleiro ---")
        mostrar_tabuleiro(tab_jogador)

        print("\n--- Tabuleiro do Computador ---")
        mostrar_tabuleiro(tab_computador, ocultar_navios=True)

        # --- TURNO DO JOGADOR ---
        print("\n[A tua vez]")
        while True:
            acao, l, c = obter_acao_jogador()

            # Caso o jogador escolha guardar a partida e sair
            if acao == "guardar":
                if guardar_jogo_json(
                    tab_jogador,
                    tab_computador,
                    ia.jogadas_feitas,
                    ia.alvos_prioritarios,
                    tiros_jogador,
                ):
                    registar_evento_txt("Jogo guardado em JSON pelo jogador.")
                    print("💾 Jogo guardado com sucesso! Até à próxima.")
                return

            # Executa o disparo no tabuleiro do computador
            res = realizar_tiro(tab_computador, l, c)
            if res == "repetido":
                print("⚠️ Já disparaste para essa posição! Escolhe outra.")
            else:
                tiros_jogador += 1
                msg = "💥 ACERTASTE num navio!" if res == "acerto" else "🌊 Água!"
                print(msg)
                registar_evento_txt(f"Jogador disparou em ({l}, {c}) -> {res}.")
                break

        # Verifica se o jogador afundou todos os navios do computador
        if frota_afundada(tab_computador):
            print("\n🎉 PARABÉNS! Afundaste toda a frota inimiga!")
            registar_estatistica_csv("Jogador", tiros_jogador)
            registar_partida_bd("Jogador", tiros_jogador)
            registar_evento_txt(f"Vitória do Jogador em {tiros_jogador} tiros.")
            break

        # --- TURNO DO COMPUTADOR (IA) ---
        print("\n[Vez do Computador]")
        l_ia, c_ia = ia.escolher_jogada()
        res_ia = realizar_tiro(tab_jogador, l_ia, c_ia)
        print(
            f"O computador disparou em ({l_ia}, {c_ia}): "
            + ("💥 ACERTOU!" if res_ia == "acerto" else "🌊 Água!")
        )
        registar_evento_txt(f"Computador disparou em ({l_ia}, {c_ia}) -> {res_ia}.")

        # Se o computador acertar num navio, regista a posição para explorar células vizinhas
        if res_ia == "acerto":
            ia.registar_acerto(l_ia, c_ia)

        # Verifica se o computador destruiu toda a frota do jogador
        if frota_afundada(tab_jogador):
            print("\n💀 DERROTA! O computador destruiu a tua frota.")
            registar_estatistica_csv("Computador", tiros_jogador)
            registar_partida_bd("Computador", tiros_jogador)
            registar_evento_txt(f"Vitória do Computador após {tiros_jogador} tiros do jogador.")
            break


if __name__ == "__main__":
    jogar()
