# 🧪 Casos de Teste e Validação — Batalha Naval

## 1. Casos de Teste Funcionais e de Sistema

| ID | Funcionalidade Testada | Pré-condições | Passos / Dados de Entrada | Resultado Esperado | Estado |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **CT-01** | Criação do tabuleiro | Nenhuma | Invocar `criar_tabuleiro()` | Devolve matriz 10×10 preenchida apenas com `'~'`. | ✅ Passou |
| **CT-02** | Posicionamento da frota | Tabuleiro vazio 10×10 | Invocar `posicionar_navios_aleatorio(tab)` | Coloca exatamente 17 células `'N'` sem sobreposições nem sair dos limites. | ✅ Passou |
| **CT-03** | Disparo válido (Água e Acerto) | Tabuleiro com navio em `(2, 3)` | Executar `realizar_tiro(tab, 2, 3)` e `realizar_tiro(tab, 0, 0)` | `(2, 3)` muda para `'X'` (retorna `'acerto'`); `(0, 0)` muda para `'O'` (retorna `'agua'`). | ✅ Passou |
| **CT-04** | Prevenção de tiro repetido | Célula `(2, 3)` já atacada (`'X'`) | Executar novamente `realizar_tiro(tab, 2, 3)` | Não altera o tabuleiro e retorna `'repetido'`, alertando o jogador. | ✅ Passou |
| **CT-05** | Validação de entrada inválida | Jogo em curso no turno do jogador | Introduzir `'abc'`, `'5'` ou `'12 15'` | Programa captura `ValueError`, exibe aviso e pede nova entrada sem encerrar. | ✅ Passou |
| **CT-06** | Condição de vitória | Tabuleiro sem células `'N'` restantes | Invocar `frota_afundada(tab)` | Devolve `True` e encerra a partida declarando o vencedor. | ✅ Passou |
| **CT-07** | Inteligência Artificial (Modo Caça) | IA acerta num navio em `(5, 5)` | Invocar `ia.registar_acerto(5, 5)` e pedir jogadas | Próximas jogadas escolhem vizinhos válidos (`(4,5)`, `(6,5)`, `(5,4)`, `(5,6)`) sem repetir coordenadas. | ✅ Passou |
| **CT-08** | Persistência JSON (Guardar/Retomar) | Partida em curso | Introduzir `'g'` no turno do jogador e reiniciar a aplicação com `'s'` | Cria `data/jogo_guardado.json` e restaura exatamente os tabuleiros e o estado da IA. | ✅ Passou |
| **CT-09** | Persistência CSV e TXT | Partida iniciada e concluída | Jogar até ao fim da partida | Regista os eventos com data/hora em `data/historico_jogos.txt` e o resultado final em `data/estatisticas.csv`. | ✅ Passou |

---

## 2. Testes Unitários Automatizados (`unittest`)

Além dos testes manuais, foi implementada uma suíte de testes automatizados em `tests/test_batalha_naval.py` utilizando a biblioteca padrão `unittest`.

### Comando de Execução

py -m unittest discover -s tests -v

### Resultado da Execução

* `test_criar_tabuleiro_dimensoes_e_agua` — **ok**
* `test_frota_afundada_quando_nao_ha_navios` — **ok**
* `test_ia_modo_caca_e_sem_repeticoes` — **ok**
* `test_persistencia_json_csv_txt_em_pasta_temporaria` — **ok**
* `test_posicionar_navios_aleatorio_coloca_frota` — **ok**
* `test_realizar_tiro_agua_acerto_e_repetido` — **ok**

**Resumo:** `Ran 6 tests in 0.095s — OK`
