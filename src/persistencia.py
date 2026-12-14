import csv
import json
import os
import sqlite3
from datetime import datetime
from contextlib import closing

# Caminho da pasta onde ficarão guardados os ficheiros de persistência de dados
PASTA_DADOS = "data"

# Caminhos completos dos três formatos obrigatórios exigidos no enunciado
FICHEIRO_JSON = os.path.join(PASTA_DADOS, "jogo_guardado.json")     # Estado completo de uma partida em curso
FICHEIRO_CSV = os.path.join(PASTA_DADOS, "estatisticas.csv")       # Histórico/estatísticas de partidas concluídas
FICHEIRO_TXT = os.path.join(PASTA_DADOS, "historico_jogos.txt")    # Registo cronológico de eventos (logs)


def garantir_pasta_dados():
    """
    Verifica se a pasta 'data/' já existe no diretório atual.
    Caso não exista, cria a pasta automaticamente (exist_ok=True evita erro se já existir).
    """
    os.makedirs(PASTA_DADOS, exist_ok=True)


def registar_evento_txt(mensagem):
    """
    Acrescenta uma linha de registo (log) com data e hora no ficheiro TXT.
    Usa o modo 'a' (append) para não apagar os registos anteriores e encoding='utf-8'
    para suportar corretamente caracteres portugueses (acentos, cedilhas, etc.).
    """
    garantir_pasta_dados()
    try:
        # Obtém a data e hora atual formatada (ex: 2026-12-03 11:30:00)
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(FICHEIRO_TXT, "a", encoding="utf-8") as f:
            f.write(f"[{agora}] {mensagem}\n")
    except OSError as e:
        # Captura erros de sistema de ficheiros (ex: falta de permissões ou disco cheio)
        print(f"⚠️ Erro ao escrever no ficheiro TXT: {e}")


def registar_estatistica_csv(vencedor, tiros_jogador):
    """
    Regista o resultado final de uma partida terminada num ficheiro CSV.
    Se o ficheiro ainda não existir, cria primeiro a linha de cabeçalho.
    Utiliza ';' como separador para facilitar a leitura em programas como o Excel em português.
    """
    garantir_pasta_dados()
    existe = os.path.isfile(FICHEIRO_CSV)
    try:
        # newline="" é recomendado pelo módulo csv do Python para evitar linhas em branco extra
        with open(FICHEIRO_CSV, "a", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f, delimiter=";")
            if not existe:
                # Escreve o cabeçalho apenas na primeira vez que o ficheiro é criado
                escritor.writerow(["data_hora", "vencedor", "tiros_jogador"])
            agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            escritor.writerow([agora, vencedor, tiros_jogador])
    except OSError as e:
        print(f"⚠️ Erro ao guardar estatísticas em CSV: {e}")


def guardar_jogo_json(tab_jogador, tab_computador, jogadas_ia, alvos_ia, tiros_jogador):
    """
    Guarda o estado atual da partida num ficheiro JSON para permitir continuar mais tarde.
    Como o formato JSON não suporta nativamente 'set' ou 'tuple' do Python,
    convertemos 'jogadas_ia' e 'alvos_ia' em listas de coordenadas.
    """
    garantir_pasta_dados()

    # Dicionário que reúne todas as informações necessárias para retomar o jogo
    estado = {
        "tab_jogador": tab_jogador,
        "tab_computador": tab_computador,
        "jogadas_ia": [list(coord) for coord in jogadas_ia],
        "alvos_ia": [list(coord) for coord in alvos_ia],
        "tiros_jogador": tiros_jogador,
    }

    try:
        # indent=4 formata o JSON de forma legível; ensure_ascii=False mantém os acentos
        with open(FICHEIRO_JSON, "w", encoding="utf-8") as f:
            json.dump(estado, f, indent=4, ensure_ascii=False)
        return True
    except OSError as e:
        print(f"⚠️ Erro ao guardar o jogo em JSON: {e}")
        return False


def carregar_jogo_json():
    """
    Lê e reconstrói uma partida guardada a partir do ficheiro JSON.
    Retorna None se não existir ficheiro guardado ou se o ficheiro estiver corrompido/inválido.
    """
    if not os.path.isfile(FICHEIRO_JSON):
        return None

    try:
        with open(FICHEIRO_JSON, "r", encoding="utf-8") as f:
            dados = json.load(f)

        # Reconstrói o conjunto (set) de jogadas feitas e a lista de tuplos dos alvos prioritários
        jogadas_ia = {tuple(coord) for coord in dados.get("jogadas_ia", [])}
        alvos_ia = [tuple(coord) for coord in dados.get("alvos_ia", [])]

        return (
            dados["tab_jogador"],
            dados["tab_computador"],
            jogadas_ia,
            alvos_ia,
            dados.get("tiros_jogador", 0),
        )
    except (OSError, json.JSONDecodeError, KeyError) as e:
        # Trata falhas de leitura, JSON mal formatado ou chaves em falta sem crashar o programa
        print(f"⚠️ Erro ao carregar o jogo guardado (JSON): {e}")
        return None

FICHEIRO_DB = os.path.join(PASTA_DADOS, "batalha_naval.db")  # Base de dados relacional SQLite


def inicializar_bd():
    """
    Cria a base de dados SQLite e a tabela 'partidas' caso ainda não existam.
    """
    garantir_pasta_dados()
    try:
        with sqlite3.connect(FICHEIRO_DB) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS partidas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    data_hora TEXT NOT NULL,
                    vencedor TEXT NOT NULL,
                    tiros_jogador INTEGER NOT NULL
                )
                """
            )
            conn.commit()
    except sqlite3.Error as e:
        print(f"⚠️ Erro ao inicializar a base de dados SQLite: {e}")


def registar_partida_bd(vencedor, tiros_jogador):
    """
    Guarda o resultado de uma partida concluída na tabela 'partidas' da base de dados SQLite.
    """
    inicializar_bd()
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with closing(sqlite3.connect(FICHEIRO_DB)) as conn:
            with conn:
                conn.execute(
                    "INSERT INTO partidas (data_hora, vencedor, tiros_jogador) VALUES (?, ?, ?)",
                    (agora, vencedor, tiros_jogador),
                )
    except sqlite3.Error as e:
        print(f"⚠️ Erro ao inserir partida na base de dados: {e}")



def obter_resumo_bd():
    """
    Devolve um dicionário com o total de vitórias do jogador, derrotas e lista de tiros por partida.
    """
    inicializar_bd()
    resumo = {"vitorias_jogador": 0, "vitorias_computador": 0, "tiros": []}
    try:
        with sqlite3.connect(FICHEIRO_DB) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT vencedor, tiros_jogador FROM partidas ORDER BY id ASC")
            registos = cursor.fetchall()
            for vencedor, tiros in registos:
                resumo["tiros"].append(tiros)
                if vencedor == "Jogador":
                    resumo["vitorias_jogador"] += 1
                else:
                    resumo["vitorias_computador"] += 1
    except sqlite3.Error as e:
        print(f"⚠️ Erro ao consultar a base de dados: {e}")
    return resumo
