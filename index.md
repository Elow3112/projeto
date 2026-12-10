# 🚢 Batalha Naval — Página do Projeto

> Jogo de estratégia por turnos contra adversário computacional desenvolvido em Python no âmbito da unidade curricular de Fundamentos de Programação.

---

## 🧩 Descrição do Problema
Os jogos de estratégia clássicos oferecem um contexto ideal para aplicar algoritmos de decisão, validação de dados, estruturas matriciais e persistência de informação. O objetivo deste projeto é desenvolver uma versão jogável da **Batalha Naval** em Python, garantindo uma experiência fluida frente a um adversário computacional capaz de efetuar jogadas válidas e explorar alvos após acertar num navio.

---

## 🎯 Objetivos
* Desenvolver uma aplicação modular em Python com separação clara de responsabilidades (`tabuleiro`, `ia`, `persistencia` e `main`).
* Implementar validação de entradas e tratamento de exceções para evitar falhas durante a execução.
* Assegurar a persistência de dados em **JSON**, **CSV** e **TXT** na pasta `data/`.
* Validar o funcionamento através de testes automatizados (`unittest`) e casos de teste documentados.

---

## ⚙️ Funcionalidades Principais
* **Grelha 10×10 e Frota Completa:** posicionamento automático de 5 tipos de navios (*Porta-aviões*, *Encouraçado*, *Cruzador*, *Submarino* e *Contratorpedeiro*), com ocultação dos navios inimigos.
* **Adversário Computacional (IA):** evita repetir jogadas e entra em *modo caça* nas posições vizinhas após acertar num navio.
* **Validação e Tratamento de Erros:** proteção contra coordenadas inválidas, fora dos limites ou disparos repetidos.
* **Persistência de Dados:** guardar/retomar partida em `data/jogo_guardado.json`, registar resultados em `data/estatisticas.csv` e eventos em `data/historico_jogos.txt`.

---

## 📸 Capturas de Ecrã

### Jogo em Execução
![Jogo em execução na consola](screenshots/gamepic1.png)
![Jogo em execução na consola](screenshots/gamepic23.png)

### Testes Automatizados
![Execução dos testes unitários](screenshots/testpic6.png)

### Persistência de Dados3
![Gravação de partida e ficheiros na pasta data](screenshots/savepic1.png)
![Gravação de partida e ficheiros na pasta data](screenshots/savepic23.png)

---

## 📖 Manual de Utilização Resumido
1. Clone ou descarregue o repositório e abra a pasta raiz do projeto no terminal.
2. Execute `py src/main.py` (ou `python3 src/main.py`).
3. No seu turno, introduza `linha coluna` (ex.: `3 4`) para disparar ou `g` para guardar e sair.
4. Ao iniciar uma nova execução, caso exista um jogo guardado, responda `s` para continuar ou `n` para começar de novo.

Para mais detalhes, consulte a documentação completa em [`docs/manual_utilizador.md`](docs/manual_utilizador.md) e [`docs/documentacao_tecnica.md`](docs/documentacao_tecnica.md).

---

## 🔗 Repositório no GitHub
* **Código-fonte e documentação:** [https://github.com/Elow3112/projeto](https://github.com/Elow3112/projeto)
