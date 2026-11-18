import random

TAMANHO = 10
NAVIOS = {
    "Porta-aviões": 5,
    "Encouraçado": 4,
    "Cruzador": 3,
    "Submarino": 3,
    "Contratorpedeiro": 2
}

def criar_tabuleiro():
    """Cria uma grelha 10x10 preenchida com água ('~')."""
    return [["~" for _ in range(TAMANHO)] for _ in range(TAMANHO)]

def mostrar_tabuleiro(tabuleiro, ocultar_navios=False):
    """Imprime o tabuleiro formatado na consola."""
    print("   " + " ".join(str(i) for i in range(TAMANHO)))
    for idx, linha in enumerate(tabuleiro):
        linha_visivel = [
            "~" if (ocultar_navios and celula == "N") else celula
            for celula in linha
        ]
        print(f"{idx:2d} " + " ".join(linha_visivel))

def posicao_valida(tabuleiro, linha, coluna, tamanho, orientacao):
    """Verifica se um navio cabe no tabuleiro sem sobrepor outros."""
    for i in range(tamanho):
        r = linha + (i if orientacao == "V" else 0)
        c = coluna + (i if orientacao == "H" else 0)
        if r >= TAMANHO or c >= TAMANHO or tabuleiro[r][c] != "~":
            return False
    return True

def posicionar_navios_aleatorio(tabuleiro):
    """Posiciona toda a frota aleatoriamente no tabuleiro."""
    for nome, tamanho in NAVIOS.items():
        colocado = False
        while not colocado:
            orientacao = random.choice(["H", "V"])
            linha = random.randint(0, TAMANHO - 1)
            coluna = random.randint(0, TAMANHO - 1)
            if posicao_valida(tabuleiro, linha, coluna, tamanho, orientacao):
                for i in range(tamanho):
                    r = linha + (i if orientacao == "V" else 0)
                    c = coluna + (i if orientacao == "H" else 0)
                    tabuleiro[r][c] = "N"
                colocado = True

def realizar_tiro(tabuleiro, linha, coluna):
    """Executa um disparo numa coordenada. Retorna o resultado ('acerto', 'agua', 'repetido')."""
    if tabuleiro[linha][coluna] == "N":
        tabuleiro[linha][coluna] = "X"
        return "acerto"
    elif tabuleiro[linha][coluna] == "~":
        tabuleiro[linha][coluna] = "O"
        return "agua"
    return "repetido"

def frota_afundada(tabuleiro):
    """Verifica se todos os navios do tabuleiro foram destruídos."""
    return all("N" not in linha for linha in tabuleiro)
