import os
import sys
import tempfile
import unittest

# Garante que a pasta 'src/' é encontrada ao executar os testes a partir da raiz do projeto
RAIZ_PROJETO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PASTA_SRC = os.path.join(RAIZ_PROJETO, "src")
if PASTA_SRC not in sys.path:
    sys.path.insert(0, PASTA_SRC)

from ia import AdversarioIA
import persistencia
from tabuleiro import (
    TAMANHO,
    criar_tabuleiro,
    frota_afundada,
    posicionar_navios_aleatorio,
    realizar_tiro,
)


class TestBatalhaNaval(unittest.TestCase):
    """Conjunto de testes automatizados para validar as principais funcionalidades do jogo."""

    def test_criar_tabuleiro_dimensoes_e_agua(self):
        """Verifica se o tabuleiro é criado com dimensões 10x10 e preenchido com água ('~')."""
        tab = criar_tabuleiro()
        self.assertEqual(len(tab), TAMANHO)
        for linha in tab:
            self.assertEqual(len(linha), TAMANHO)
            self.assertTrue(all(celula == "~" for celula in linha))

    def test_posicionar_navios_aleatorio_coloca_frota(self):
        """Verifica se o posicionamento aleatório coloca navios ('N') no tabuleiro."""
        tab = criar_tabuleiro()
        posicionar_navios_aleatorio(tab)
        total_celulas_navio = sum(linha.count("N") for linha in tab)
        # Porta-aviões(5) + Encouraçado(4) + Cruzador(3) + Submarino(3) + Contratorpedeiro(2) = 17 células
        self.assertEqual(total_celulas_navio, 17)
        self.assertFalse(frota_afundada(tab))

    def test_realizar_tiro_agua_acerto_e_repetido(self):
        """Testa disparos na água ('O'), num navio ('X') e numa posição já atacada."""
        tab = criar_tabuleiro()
        tab[2][3] = "N"

        # Primeiro tiro em (2, 3) deve acertar no navio
        self.assertEqual(realizar_tiro(tab, 2, 3), "acerto")
        self.assertEqual(tab[2][3], "X")

        # Segundo tiro na mesma posição (2, 3) deve ser detetado como repetido
        self.assertEqual(realizar_tiro(tab, 2, 3), "repetido")

        # Tiro numa célula vazia (0, 0) deve resultar em água ('O')
        self.assertEqual(realizar_tiro(tab, 0, 0), "agua")
        self.assertEqual(tab[0][0], "O")

    def test_frota_afundada_quando_nao_ha_navios(self):
        """Verifica se frota_afundada() devolve True quando não restam células 'N'."""
        tab = criar_tabuleiro()
        tab[4][4] = "X"
        self.assertTrue(frota_afundada(tab))

    def test_ia_modo_caca_e_sem_repeticoes(self):
        """Verifica se a IA escolhe vizinhos após acertar e nunca repete coordenadas."""
        ia = AdversarioIA()
        ia.registar_acerto(5, 5)

        jogada_1 = ia.escolher_jogada()
        jogada_2 = ia.escolher_jogada()

        # As primeiras jogadas devem estar entre os vizinhos válidos de (5, 5)
        vizinhos_validos = {(4, 5), (6, 5), (5, 4), (5, 6)}
        self.assertIn(jogada_1, vizinhos_validos)
        self.assertIn(jogada_2, vizinhos_validos)
        self.assertNotEqual(jogada_1, jogada_2)

    def test_persistencia_json_csv_txt_em_pasta_temporaria(self):
        """
        Testa a gravação e leitura em JSON, CSV e TXT numa pasta temporária
        para não poluir os dados reais do utilizador durante os testes.
        """
        with tempfile.TemporaryDirectory() as tmp_dir:
            # Redireciona temporariamente os caminhos de persistência para a pasta temporária
            orig_pasta = persistencia.PASTA_DADOS
            orig_json = persistencia.FICHEIRO_JSON
            orig_csv = persistencia.FICHEIRO_CSV
            orig_txt = persistencia.FICHEIRO_TXT

            try:
                persistencia.PASTA_DADOS = tmp_dir
                persistencia.FICHEIRO_JSON = os.path.join(tmp_dir, "jogo_guardado.json")
                persistencia.FICHEIRO_CSV = os.path.join(tmp_dir, "estatisticas.csv")
                persistencia.FICHEIRO_TXT = os.path.join(tmp_dir, "historico_jogos.txt")

                tab_j = criar_tabuleiro()
                tab_c = criar_tabuleiro()
                jogadas = {(0, 0)}
                alvos = [(0, 1)]

                # Testa guardar e carregar JSON
                self.assertTrue(persistencia.guardar_jogo_json(tab_j, tab_c, jogadas, alvos, 3))
                carregado = persistencia.carregar_jogo_json()
                self.assertIsNotNone(carregado)
                _, _, jogadas_lidas, alvos_lidos, tiros_lidos = carregado
                self.assertEqual(jogadas_lidas, jogadas)
                self.assertEqual(alvos_lidos, alvos)
                self.assertEqual(tiros_lidos, 3)

                # Testa registo CSV e TXT
                persistencia.registar_estatistica_csv("Jogador", 3)
                persistencia.registar_evento_txt("Evento de teste unitário.")

                self.assertTrue(os.path.isfile(persistencia.FICHEIRO_CSV))
                self.assertTrue(os.path.isfile(persistencia.FICHEIRO_TXT))
            finally:
                # Restaura sempre os caminhos originais
                persistencia.PASTA_DADOS = orig_pasta
                persistencia.FICHEIRO_JSON = orig_json
                persistencia.FICHEIRO_CSV = orig_csv
                persistencia.FICHEIRO_TXT = orig_txt


if __name__ == "__main__":
    unittest.main()
