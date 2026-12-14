import tkinter as tk
from tkinter import messagebox

from estatisticas_graficas import gerar_grafico_estatisticas
from ia import AdversarioIA
from persistencia import (
    carregar_jogo_json,
    guardar_jogo_json,
    registar_estatistica_csv,
    registar_evento_txt,
    registar_partida_bd,
)
from tabuleiro import (
    TAMANHO,
    criar_tabuleiro,
    frota_afundada,
    posicionar_navios_aleatorio,
    realizar_tiro,
)


class BatalhaNavalGUI:
    """
    Classe responsável pela interface gráfica (GUI) do jogo Batalha Naval utilizando Tkinter.
    Separa a camada visual da lógica do jogo, reutilizando os módulos 'tabuleiro', 'ia' e 'persistencia'.
    """

    def __init__(self, root):
        """
        Construtor da interface gráfica:
        1. Configura a janela principal;
        2. Inicializa a IA, os contadores e os dois tabuleiros 10x10;
        3. Constrói os elementos visuais e verifica se existe uma partida guardada.
        """
        self.root = root
        self.root.title("🚢 Batalha Naval — Interface Gráfica")

        # Estado lógico inicial da partida
        self.ia = AdversarioIA()
        self.tiros_jogador = 0
        self.jogo_terminado = False

        # Criação dos tabuleiros e posicionamento aleatório das frotas
        self.tab_jogador = criar_tabuleiro()
        self.tab_computador = criar_tabuleiro()
        posicionar_navios_aleatorio(self.tab_jogador)
        posicionar_navios_aleatorio(self.tab_computador)

        # Montagem dos widgets gráficos e verificação de retoma de jogo
        self._construir_interface()
        self._perguntar_retomar_jogo()
        self._atualizar_ecra()

    def _construir_interface(self):
        """
        Cria e organiza todos os componentes visuais da janela:
        - Cabeçalho com mensagens de estado e contador de tiros;
        - Duas grelhas 10x10 de botões (tabuleiro do jogador e tabuleiro do computador);
        - Barra inferior com botões de ação (Novo Jogo, Guardar e Ver Gráfico).
        """
        # --- Secção superior: mensagens informativas ---
        topo = tk.Frame(self.root, padx=10, pady=8)
        topo.pack()

        self.lbl_estado = tk.Label(
            topo,
            text="A sua vez: clique numa célula do Tabuleiro do Computador para disparar!",
            font=("Arial", 11, "bold"),
        )
        self.lbl_estado.pack()

        self.lbl_info = tk.Label(topo, text="Tiros efetuados: 0", font=("Arial", 10))
        self.lbl_info.pack()

        # --- Secção central: grelhas dos dois tabuleiros ---
        grelhas = tk.Frame(self.root, padx=10, pady=5)
        grelhas.pack()

        # Painel esquerdo: Tabuleiro do Jogador (apenas visualização, botões desativados)
        frame_jog = tk.LabelFrame(grelhas, text="O Teu Tabuleiro", padx=6, pady=6)
        frame_jog.grid(row=0, column=0, padx=10)

        self.botoes_jogador = []
        for r in range(TAMANHO):
            linha_btns = []
            for c in range(TAMANHO):
                btn = tk.Button(
                    frame_jog,
                    text="~",
                    width=3,
                    height=1,
                    state=tk.DISABLED,  # O jogador não clica no seu próprio tabuleiro
                    font=("Consolas", 10, "bold"),
                )
                btn.grid(row=r, column=c, padx=1, pady=1)
                linha_btns.append(btn)
            self.botoes_jogador.append(linha_btns)

        # Painel direito: Tabuleiro do Computador (células clicáveis para efetuar disparos)
        frame_comp = tk.LabelFrame(grelhas, text="Tabuleiro do Computador", padx=6, pady=6)
        frame_comp.grid(row=0, column=1, padx=10)

        self.botoes_computador = []
        for r in range(TAMANHO):
            linha_btns = []
            for c in range(TAMANHO):
                # Usa argumentos por omissão (linha=r, coluna=c) para capturar corretamente cada coordenada
                btn = tk.Button(
                    frame_comp,
                    text="~",
                    width=3,
                    height=1,
                    font=("Consolas", 10, "bold"),
                    command=lambda linha=r, coluna=c: self._disparar_jogador(linha, coluna),
                )
                btn.grid(row=r, column=c, padx=1, pady=1)
                linha_btns.append(btn)
            self.botoes_computador.append(linha_btns)

        # --- Secção inferior: botões de controlo da aplicação ---
        acoes = tk.Frame(self.root, padx=10, pady=10)
        acoes.pack()

        tk.Button(acoes, text="Novo Jogo", command=self._novo_jogo).grid(row=0, column=0, padx=5)
        tk.Button(acoes, text="Guardar Jogo (JSON)", command=self._guardar_jogo).grid(
            row=0, column=1, padx=5
        )
        tk.Button(acoes, text="Ver Gráfico", command=self._abrir_grafico).grid(
            row=0, column=2, padx=5
        )

    def _perguntar_retomar_jogo(self):
        """
        Verifica se existe um ficheiro JSON de partida guardada.
        Se existir, pergunta ao utilizador através de uma caixa de diálogo se pretende retomá-la.
        """
        dados = carregar_jogo_json()
        if dados is not None:
            continuar = messagebox.askyesno(
                "Jogo Guardado",
                "Foi encontrado um jogo guardado. Deseja continuar essa partida?",
            )
            if continuar:
                # Restaura os tabuleiros, o histórico/alvos da IA e o número de tiros do jogador
                (
                    self.tab_jogador,
                    self.tab_computador,
                    jogadas_ia,
                    alvos_ia,
                    self.tiros_jogador,
                ) = dados
                self.ia.jogadas_feitas = jogadas_ia
                self.ia.alvos_prioritarios = alvos_ia
                registar_evento_txt("Partida retomada na interface gráfica (JSON).")

    def _novo_jogo(self):
        """
        Reinicia completamente o estado da partida: cria uma nova IA, limpa os contadores
        e gera novos tabuleiros com frotas posicionadas aleatoriamente.
        """
        self.ia = AdversarioIA()
        self.tiros_jogador = 0
        self.jogo_terminado = False
        self.tab_jogador = criar_tabuleiro()
        self.tab_computador = criar_tabuleiro()
        posicionar_navios_aleatorio(self.tab_jogador)
        posicionar_navios_aleatorio(self.tab_computador)

        registar_evento_txt("Nova partida iniciada na interface gráfica.")
        self.lbl_estado.config(text="Nova partida iniciada! Dispare no tabuleiro do computador.")
        self._atualizar_ecra()

    def _guardar_jogo(self):
        """
        Guarda o estado atual da partida em curso no ficheiro JSON para retomar mais tarde.
        Impede a gravação se a partida já tiver terminado.
        """
        if self.jogo_terminado:
            messagebox.showinfo("Aviso", "A partida já terminou.")
            return

        ok = guardar_jogo_json(
            self.tab_jogador,
            self.tab_computador,
            self.ia.jogadas_feitas,
            self.ia.alvos_prioritarios,
            self.tiros_jogador,
        )
        if ok:
            registar_evento_txt("Jogo guardado em JSON a partir da interface gráfica.")
            messagebox.showinfo("Guardado", "💾 Jogo guardado com sucesso em JSON!")

    def _abrir_grafico(self):
        """
        Chama o módulo de visualização gráfica para gerar e apresentar o gráfico
        estatístico das partidas registadas na base de dados SQLite.
        """
        caminho = gerar_grafico_estatisticas(mostrar_janela=True)
        if caminho is None:
            messagebox.showinfo(
                "Estatísticas",
                "Ainda não há partidas concluídas na base de dados ou o matplotlib não está instalado.",
            )

    def _disparar_jogador(self, linha, coluna):
        """
        Executa a jogada do utilizador ao clicar numa célula (linha, coluna) do tabuleiro inimigo:
        1. Valida se o jogo ainda decorre e se a célula não foi repetida;
        2. Atualiza o estado e os registos (TXT);
        3. Verifica vitória do jogador (registando em CSV e SQLite) ou passa a vez à IA.
        """
        if self.jogo_terminado:
            return

        res = realizar_tiro(self.tab_computador, linha, coluna)
        if res == "repetido":
            self.lbl_estado.config(
                text=f"⚠️ Já disparou em ({linha}, {coluna}). Escolha outra célula."
            )
            return

        # Contabiliza o disparo válido e atualiza a mensagem de estado
        self.tiros_jogador += 1
        registar_evento_txt(f"[GUI] Jogador disparou em ({linha}, {coluna}) -> {res}.")

        if res == "acerto":
            self.lbl_estado.config(text=f"💥 Acertou num navio em ({linha}, {coluna})!")
        else:
            self.lbl_estado.config(text=f"🌊 Água em ({linha}, {coluna}).")

        self._atualizar_ecra()

        # Verifica se toda a frota do computador foi afundada
        if frota_afundada(self.tab_computador):
            self.jogo_terminado = True
            registar_estatistica_csv("Jogador", self.tiros_jogador)
            registar_partida_bd("Jogador", self.tiros_jogador)
            registar_evento_txt(f"[GUI] Vitória do Jogador em {self.tiros_jogador} tiros.")
            self._atualizar_ecra()
            messagebox.showinfo(
                "Vitória",
                f"🎉 Parabéns! Afundou toda a frota inimiga em {self.tiros_jogador} tiros!",
            )
            return

        # Caso o jogo continue, executa imediatamente o turno do computador
        self._turno_computador()

    def _turno_computador(self):
        """
        Executa o turno do adversário computacional (IA):
        1. Solicita à IA a próxima coordenada de ataque;
        2. Efetua o disparo no tabuleiro do jogador e informa a IA em caso de acerto;
        3. Verifica se a frota do jogador foi destruída.
        """
        l_ia, c_ia = self.ia.escolher_jogada()
        res_ia = realizar_tiro(self.tab_jogador, l_ia, c_ia)
        registar_evento_txt(f"[GUI] Computador disparou em ({l_ia}, {c_ia}) -> {res_ia}.")

        if res_ia == "acerto":
            # Ativa o modo 'Caça' da IA para explorar as células vizinhas
            self.ia.registar_acerto(l_ia, c_ia)
            self.lbl_estado.config(
                text=f"💥 O computador acertou em ({l_ia}, {c_ia})! A sua vez de disparar."
            )
        else:
            self.lbl_estado.config(
                text=f"🌊 O computador falhou em ({l_ia}, {c_ia}). A sua vez de disparar."
            )

        self._atualizar_ecra()

        # Verifica se toda a frota do jogador foi afundada
        if frota_afundada(self.tab_jogador):
            self.jogo_terminado = True
            registar_estatistica_csv("Computador", self.tiros_jogador)
            registar_partida_bd("Computador", self.tiros_jogador)
            registar_evento_txt(
                f"[GUI] Vitória do Computador após {self.tiros_jogador} tiros do jogador."
            )
            self._atualizar_ecra()
            messagebox.showwarning(
                "Derrota", "💀 O computador destruiu a sua frota!"
            )

    def _atualizar_ecra(self):
        """
        Sincroniza o aspeto visual de todos os botões das duas grelhas com o estado
        das matrizes 'tab_jogador' e 'tab_computador' (texto, cores e estado ativo/desativado).
        """
        self.lbl_info.config(text=f"Tiros efetuados: {self.tiros_jogador}")

        for r in range(TAMANHO):
            for c in range(TAMANHO):
                # --- Atualização visual do tabuleiro do jogador ---
                val_j = self.tab_jogador[r][c]
                btn_j = self.botoes_jogador[r][c]
                btn_j.config(text=val_j)
                if val_j == "N":
                    btn_j.config(bg="#4a90e2", fg="white")   # Navio intacto (azul escuro)
                elif val_j == "X":
                    btn_j.config(bg="#e74c3c", fg="white")   # Navio atingido (vermelho)
                elif val_j == "O":
                    btn_j.config(bg="#d6eaf8", fg="#2c3e50") # Tiro na água (azul claro)
                else:
                    btn_j.config(bg="#ebf5fb", fg="#2c3e50") # Água por explorar

                # --- Atualização visual do tabuleiro do computador ---
                val_c = self.tab_computador[r][c]
                btn_c = self.botoes_computador[r][c]

                # Oculta os navios ('N') enquanto a partida está a decorrer
                if val_c == "N" and not self.jogo_terminado:
                    texto_c = "~"
                    cor_bg = "#ebf5fb"
                elif val_c == "N" and self.jogo_terminado:
                    # Revela os navios restantes quando o jogo termina
                    texto_c = "N"
                    cor_bg = "#aed6f1"
                elif val_c == "X":
                    texto_c = "X"
                    cor_bg = "#e74c3c"
                elif val_c == "O":
                    texto_c = "O"
                    cor_bg = "#d6eaf8"
                else:
                    texto_c = "~"
                    cor_bg = "#ebf5fb"

                # Desativa o botão se a célula já foi atacada ou se o jogo acabou
                estado_btn = (
                    tk.NORMAL
                    if (val_c in ("~", "N") and not self.jogo_terminado)
                    else tk.DISABLED
                )
                btn_c.config(text=texto_c, bg=cor_bg, fg="#2c3e50", state=estado_btn)


def iniciar_gui():
    """
    Função de entrada que cria a janela principal do Tkinter e inicia o ciclo de eventos.
    """
    root = tk.Tk()
    BatalhaNavalGUI(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_gui()
