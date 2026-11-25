import random
from tabuleiro import TAMANHO

class AdversarioIA:
    """
    Classe que gere a inteligência artificial (IA) do computador 
    para decidir onde efetuar os disparos de forma inteligente.
    """
    def __init__(self):
        self.jogadas_feitas = set()       # Armazena as coordenadas já jogadas para evitar repetições
        self.alvos_prioritarios = []      # Lista de células vizinhas a atacar após acertar num navio

    def escolher_jogada(self):
        """
        Escolhe a próxima coordenada de ataque. 
        Modo 'Caça' se houver alvos prioritários na lista, senão joga aleatoriamente.
        """
        # Se o computador acertou num navio anteriormente, ataca os vizinhos primeiro (modo inteligente)
        while self.alvos_prioritarios:
            r, c = self.alvos_prioritarios.pop(0)
            if (r, c) not in self.jogadas_feitas:
                self.jogadas_feitas.add((r, c))
                return r, c

        # Caso contrário, escolhe uma jogada totalmente aleatória válida
        while True:
            r = random.randint(0, TAMANHO - 1)
            c = random.randint(0, TAMANHO - 1)
            if (r, c) not in self.jogadas_feitas:
                self.jogadas_feitas.add((r, c))
                return r, c

    def registar_acerto(self, linha, coluna):
        """
        Adiciona as células vizinhas (cima, baixo, esquerda, direita) 
        à lista de prioridades após o computador acertar num navio.
        """
        vizinhos = [
            (linha - 1, coluna), (linha + 1, coluna),
            (linha, coluna - 1), (linha, coluna + 1)
        ]
        for r, c in vizinhos:
            # Verifica se o vizinho está dentro dos limites da grelha e ainda não foi jogado
            if 0 <= r < TAMANHO and 0 <= c < TAMANHO and (r, c) not in self.jogadas_feitas:
                self.alvos_prioritarios.append((r, c))
