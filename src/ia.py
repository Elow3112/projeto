import random
from tabuleiro import TAMANHO

class AdversarioIA:
    def __init__(self):
        self.jogadas_feitas = set()
        self.alvos_prioritarios = []

    def escolher_jogada(self):
        """Escolhe a próxima coordenada (modo caça se houver alvos, senão aleatório)."""
        while self.alvos_prioritarios:
            r, c = self.alvos_prioritarios.pop(0)
            if (r, c) not in self.jogadas_feitas:
                self.jogadas_feitas.add((r, c))
                return r, c

        while True:
            r = random.randint(0, TAMANHO - 1)
            c = random.randint(0, TAMANHO - 1)
            if (r, c) not in self.jogadas_feitas:
                self.jogadas_feitas.add((r, c))
                return r, c

    def registar_acerto(self, linha, coluna):
        """Adiciona as células vizinhas à lista de prioridades após acertar num navio."""
        vizinhos = [
            (linha - 1, coluna), (linha + 1, coluna),
            (linha, coluna - 1), (linha, coluna + 1)
        ]
        for r, c in vizinhos:
            if 0 <= r < TAMANHO and 0 <= c < TAMANHO and (r, c) not in self.jogadas_feitas:
                self.alvos_prioritarios.append((r, c))
