import random

# Constantes globais do jogo
TAMANHO = 10  # Tamanho da grelha (10x10)
NAVIOS = {
    "Porta-aviões": 5,
    "Encouraçado": 4,
    "Cruzador": 3,
    "Submarino": 3,
    "Contratorpedeiro": 2
}

def criar_tabuleiro():
    """
    Cria uma grelha 10x10 preenchida com água ('~').
    Utiliza uma compreensão de listas (list comprehension) bidimensional.
    """
    return [["~" for _ in range(TAMANHO)] for _ in range(TAMANHO)]

def mostrar_tabuleiro(tabuleiro, ocultar_navios=False):
    """
    Imprime o tabuleiro formatado na consola com coordenadas nas linhas e colunas.
    Se 'ocultar_navios' for True, esconde os navios ('N') do jogador adversário mostrando apenas água ('~').
    """
    print("   " + " ".join(str(i) for i in range(TAMANHO)))
    for idx, linha in enumerate(tabuleiro):
        linha_visivel = [
            "~" if (ocultar_navios and celula == "N") else celula
            for celula in linha
        ]
        print(f"{idx:2d} " + " ".join(linha_visivel))

def posicao_valida(tabuleiro, linha, coluna, tamanho, orientacao):
    """
    Verifica se um navio cabe no tabuleiro na posição indicada 
    sem sair dos limites e sem se sobrepor a outro navio já existente.
    """
    for i in range(tamanho):
        # Calcula a posição linha (r) e coluna (c) consoante a orientação seja Vertical ('V') ou Horizontal ('H')
        r = linha + (i if orientacao == "V" else 0)
        c = coluna + (i if orientacao == "H" else 0)
        # Se ultrapassar o tamanho ou a célula já estiver ocupada por um navio ('N'), a posição é inválida
        if r >= TAMANHO or c >= TAMANHO or tabuleiro[r][c] != "~":
            return False
    return True

def posicionar_navios_aleatorio(tabuleiro):
    """
    Posiciona toda a frota de navios de forma totalmente aleatória no tabuleiro.
    """
    for nome, tamanho in NAVIOS.items():
        colocado = False
        while not colocado:
            orientacao = random.choice(["H", "V"])
            linha = random.randint(0, TAMANHO - 1)
            coluna = random.randint(0, TAMANHO - 1)
            
            # Se a posição for válida, coloca o navio marcando com 'N'
            if posicao_valida(tabuleiro, linha, coluna, tamanho, orientacao):
                for i in range(tamanho):
                    r = linha + (i if orientacao == "V" else 0)
                    c = coluna + (i if orientacao == "H" else 0)
                    tabuleiro[r][c] = "N"
                colocado = True

def realizar_tiro(tabuleiro, linha, coluna):
    """
    Executa um disparo numa determinada coordenada do tabuleiro.
    Retorna 'acerto' se atingiu um navio ('N'), 'agua' se acertou numa célula vazia ('~'),
    ou 'repetido' se já lá tiver disparado antes ('X' ou 'O').
    """
    if tabuleiro[linha][coluna] == "N":
        tabuleiro[linha][coluna] = "X"  # Marca acerto com 'X'
        return "acerto"
    elif tabuleiro[linha][coluna] == "~":
        tabuleiro[linha][coluna] = "O"  # Marca falço/água com 'O'
        return "agua"
    return "repetido"

def frota_afundada(tabuleiro):
    """
    Verifica se todos os navios do tabuleiro foram completamente destruídos.
    Retorna True se já não existir nenhum 'N' no tabuleiro.
    """
    return all("N" not in linha for linha in tabuleiro)
