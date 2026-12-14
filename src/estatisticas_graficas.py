import os
from persistencia import PASTA_DADOS, obter_resumo_bd

FICHEIRO_GRAFICO = os.path.join(PASTA_DADOS, "resumo_estatisticas.png")


def gerar_grafico_estatisticas(mostrar_janela=True):
    """
    Gera um gráfico com o resumo de vitórias/derrotas e tiros por partida.
    Devolve o caminho do ficheiro PNG gerado ou None se não houver dados / matplotlib indisponível.
    """
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("⚠️ A biblioteca 'matplotlib' não está instalada. Instale com: pip install matplotlib")
        return None

    resumo = obter_resumo_bd()
    total_jogos = resumo["vitorias_jogador"] + resumo["vitorias_computador"]

    if total_jogos == 0:
        print("ℹ️ Ainda não existem partidas registadas na base de dados para gerar gráfico.")
        return None

    os.makedirs(PASTA_DADOS, exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    # Gráfico 1: Vitórias vs Derrotas
    categorias = ["Jogador", "Computador"]
    valores = [resumo["vitorias_jogador"], resumo["vitorias_computador"]]
    ax1.bar(categorias, valores)
    ax1.set_title("Vitórias por Jogador")
    ax1.set_ylabel("Nº de partidas")

    # Gráfico 2: Tiros do jogador por partida
    jogos_idx = list(range(1, len(resumo["tiros"]) + 1))
    ax2.plot(jogos_idx, resumo["tiros"], marker="o")
    ax2.set_title("Tiros do Jogador por Partida")
    ax2.set_xlabel("Partida")
    ax2.set_ylabel("Nº de tiros")

    plt.tight_layout()
    plt.savefig(FICHEIRO_GRAFICO, dpi=150)

    if mostrar_janela:
        plt.show()
    else:
        plt.close(fig)

    return FICHEIRO_GRAFICO


if __name__ == "__main__":
    gerar_grafico_estatisticas(mostrar_janela=True)
