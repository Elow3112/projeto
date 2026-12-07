# 📖 Manual de Utilizador — Batalha Naval

## 1. Introdução
A aplicação **Batalha Naval** é um jogo de estratégia por turnos desenvolvido em Python, onde o jogador enfrenta um adversário computacional dotado de Inteligência Artificial (IA). O objetivo consiste em localizar e afundar toda a frota inimiga antes que o computador destrua a frota do jogador.

---

## 2. Requisitos do Sistema
* **Sistema Operativo:** Windows, macOS ou Linux.
* **Software necessário:** Python 3.x instalado no computador.
* **Dependências externas:** Nenhuma (utiliza apenas a biblioteca padrão do Python).

---

## 3. Instalação e Execução

1. **Obter o código-fonte:**
   Abra o terminal (ou PowerShell) e clone o repositório:
   git clone [https://github.com/Elow3112/projeto.git](https://github.com/Elow3112/projeto.git)
   cd projeto
*(Caso tenha descarregado o ficheiro ZIP a partir do GitHub, extraia a pasta e abra o terminal na raiz do projeto).*

2. **Iniciar o jogo:**
Execute o ficheiro principal a partir da pasta raiz do projeto:
*(Em sistemas macOS ou Linux, utilize `python3 src/main.py`).*

---

## 4. Como Jogar

### 4.1. Início da Partida e Retoma de Jogo

* Ao iniciar, caso exista uma partida guardada anteriormente (`data/jogo_guardado.json`), o programa pergunta se pretende continuar (`s` para sim, `n` para iniciar um novo jogo).
* Num novo jogo, as duas frotas (5 navios cada: *Porta-aviões*, *Encouraçado*, *Cruzador*, *Submarino* e *Contratorpedeiro*) são posicionadas automaticamente numa grelha de **10×10** (linhas e colunas numeradas de `0` a `9`).

### 4.2. Legenda dos Tabuleiros

Durante a partida, são apresentados dois tabuleiros na consola:

* **O Teu Tabuleiro:** mostra a posição dos seus navios e os disparos efetuados pelo computador.
* **Tabuleiro do Computador:** oculta os navios inimigos até serem atingidos.

| Símbolo | Significado |
| --- | --- |
| `~` | Água (posição ainda não atacada ou navio inimigo oculto) |
| `N` | Navio do jogador intacto |
| `X` | Navio atingido (acerto) |
| `O` | Tiro na água (falhanço) |

### 4.3. Comandos Durante o Turno do Jogador

Quando surgir a mensagem `[A tua vez]`, introduza uma das seguintes opções e prima **Enter**:

* **Disparar numa coordenada:** escreva o número da **linha** e o número da **coluna** separados por um espaço (exemplo: `3 4` para atacar a linha 3, coluna 4).
* **Guardar e sair:** escreva `g` (ou `G`) para guardar o progresso atual no ficheiro JSON e encerrar a aplicação em segurança.

### 4.4. Fim do Jogo

* A partida termina assim que um dos jogadores tiver todos os seus navios atingidos (`X`).
* O resultado final é apresentado no ecrã e registado automaticamente nas estatísticas (`data/estatisticas.csv`).

---

## 5. Resolução de Problemas Comuns

* **Mensagem `Entrada inválida`:** ocorre se introduzir letras (exceto `g`), apenas um número ou coordenadas fora do intervalo `0` a `9`. Basta repetir a jogada com o formato correto (`linha coluna`).
* **Mensagem `Já disparaste para essa posição`:** indica que a célula escolhida já foi atacada anteriormente (`X` ou `O`). Escolha uma nova coordenada.

