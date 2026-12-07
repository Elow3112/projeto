
# 🛠️ Documentação Técnica — Batalha Naval

## 1. Arquitetura Geral do Projeto
A aplicação segue uma **arquitetura modular** estruturada em quatro ficheiros principais dentro da diretoria `src/`, separando claramente a lógica de domínio, a inteligência artificial, a persistência de dados e a interface com o utilizador:

projeto/
├── src/
│   ├── main.py           # Ponto de entrada, ciclo principal do jogo e interação na consola
│   ├── tabuleiro.py      # Representação da grelha, posicionamento de navios e regras de disparo
│   ├── ia.py             # Algoritmo de decisão do adversário computacional (modo caça)
│   └── persistencia.py   # Leitura e gravação de dados em JSON, CSV e TXT
├── data/
│   ├── jogo_guardado.json
│   ├── estatisticas.csv
│   └── historico_jogos.txt
├── tests/
│   └── test_batalha_naval.py
└── docs/
    ├── manual_utilizador.md
    ├── documentacao_tecnica.md
    └── casos_teste.md

---

## 2. Descrição dos Módulos e Funções

### 2.1. `src/tabuleiro.py`

Gere o estado e as regras do tabuleiro de jogo (`TAMANHO = 10`).

* `criar_tabuleiro()`: cria e devolve uma matriz bidimensional (`list` de `list`) 10×10 inicializada com `'~'`.
* `mostrar_tabuleiro(tabuleiro, ocultar_navios=False)`: apresenta a grelha formatada no terminal, ocultando os caracteres `'N'` quando `ocultar_navios=True`.
* `posicao_valida(tabuleiro, linha, coluna, tamanho, orientacao)`: valida se um navio cabe dentro dos limites da matriz (`0..9`) e não colide com navios já colocados.
* `posicionar_navios_aleatorio(tabuleiro)`: distribui aleatoriamente os 5 navios definidos no dicionário `NAVIOS` (total de 17 células).
* `realizar_tiro(tabuleiro, linha, coluna)`: atualiza a célula alvo (`'N'` $\rightarrow$ `'X'`, `'~'` $\rightarrow$ `'O'`) e devolve `'acerto'`, `'agua'` ou `'repetido'`.
* `frota_afundada(tabuleiro)`: verifica se já não restam células `'N'` na grelha.

### 2.2. `src/ia.py`

Implementa a classe `AdversarioIA`, responsável pela tomada de decisão do computador.

* **Atributos:**
* `jogadas_feitas` (`set` de tuplos `(linha, coluna)`): garante consultas em $O(1)$ para impedir disparos repetidos.
* `alvos_prioritarios` (`list` de tuplos): fila de coordenadas vizinhas a explorar após um acerto.


* **Métodos:**
* `escolher_jogada()`: seleciona prioritariamente coordenadas de `alvos_prioritarios` (modo caça); caso a lista esteja vazia, escolhe uma coordenada aleatória ainda não jogada.
* `registar_acerto(linha, coluna)`: adiciona as 4 células adjacentes (cima, baixo, esquerda, direita) válidas à lista de alvos prioritários.



### 2.3. `src/persistencia.py`

Assegura o armazenamento persistente na pasta `data/` nos três formatos obrigatórios:

* **TXT (`registar_evento_txt`):** grava registos cronológicos (*logs*) de início, disparos, vitórias e gravações em `data/historico_jogos.txt`.
* **CSV (`registar_estatistica_csv`):** guarda o histórico de partidas concluídas (`data_hora;vencedor;tiros_jogador`) em `data/estatisticas.csv`.
* **JSON (`guardar_jogo_json` e `carregar_jogo_json`):** serializa e desserializa o estado completo da partida (tabuleiros, jogadas da IA, alvos prioritários e contador de tiros) em `data/jogo_guardado.json`.

### 2.4. `src/main.py`

Coordena o fluxo da aplicação:

* `obter_acao_jogador()`: lê a entrada do utilizador, valida o formato e os limites numéricos e captura exceções (`ValueError`).
* `jogar()`: gerencia a opção de retomar partida, alterna os turnos entre jogador e IA, invoca a persistência de dados e verifica as condições de vitória.

---

## 3. Validação de Dados e Tratamento de Exceções

Para garantir a robustez da aplicação face a entradas inesperadas ou falhas de ficheiros:

* **Entradas do utilizador (`src/main.py`):** utilização de blocos `try ... except ValueError` para tratar textos não numéricos, número incorreto de argumentos ou coordenadas fora dos limites `0..9`.
* **Operações de leitura/escrita (`src/persistencia.py`):** utilização de blocos `try ... except (OSError, json.JSONDecodeError, KeyError)` para impedir falhas críticas caso um ficheiro esteja corrompido ou inacessível.

