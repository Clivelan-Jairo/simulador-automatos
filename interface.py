import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from parser import ParserAutomato


class InterfaceGrafica:
    """Interface grafica do simulador usando Tkinter e ttk."""

    ARQUIVOS_EXEMPLO = {
        "AFD": {
            "automato": Path("automatos") / "afd_exemplo.json",
            "palavras": Path("palavras") / "palavras_afd.txt",
        },
        "AFN": {
            "automato": Path("automatos") / "afn_exemplo.json",
            "palavras": Path("palavras") / "palavras_afn.txt",
        },
    }

    def __init__(self):
        self.parser = ParserAutomato()
        self.base_dir = Path(__file__).resolve().parent
        self.automato = None
        self.palavras = []
        self.caminhos = {}
        self.tipo_automato = "-"
        self.nome_arquivo_json = "-"
        self.nome_arquivo_txt = "-"

        self.janela = tk.Tk()
        self.tipo_selecionado = tk.StringVar(value="AFD")
        self.janela.title("Simulador de Aut\u00f4matos Finitos")
        self.janela.geometry("1120x760")
        self.janela.minsize(980, 660)

        self._configurar_estilo()
        self._criar_componentes()

    def executar(self):
        """Inicia o loop principal da janela."""
        self.janela.mainloop()

    def _configurar_estilo(self):
        """Define uma aparencia organizada para os componentes ttk."""
        estilo = ttk.Style(self.janela)
        estilo.theme_use("clam")

        estilo.configure("TFrame", background="#f4f6f8")
        estilo.configure("Header.TFrame", background="#1f2937")
        estilo.configure("TLabel", background="#f4f6f8", foreground="#111827", font=("Segoe UI", 10))
        estilo.configure(
            "Title.TLabel",
            background="#1f2937",
            foreground="#ffffff",
            font=("Segoe UI", 18, "bold"),
        )
        estilo.configure("Section.TLabel", font=("Segoe UI", 11, "bold"))
        estilo.configure("TButton", font=("Segoe UI", 10), padding=(12, 8))
        estilo.configure("TRadiobutton", background="#f4f6f8", font=("Segoe UI", 10))
        estilo.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _criar_componentes(self):
        """Monta a estrutura visual da janela."""
        self.janela.columnconfigure(0, weight=1)
        self.janela.rowconfigure(1, weight=1)

        cabecalho = ttk.Frame(self.janela, style="Header.TFrame", padding=18)
        cabecalho.grid(row=0, column=0, sticky="ew")
        ttk.Label(
            cabecalho,
            text="Simulador de Aut\u00f4matos Finitos",
            style="Title.TLabel",
        ).pack(anchor="w")

        conteudo = ttk.Frame(self.janela, padding=16)
        conteudo.grid(row=1, column=0, sticky="nsew")
        conteudo.columnconfigure(0, weight=0)
        conteudo.columnconfigure(1, weight=1)
        conteudo.rowconfigure(1, weight=1)

        self._criar_barra_acoes(conteudo)
        self._criar_painel_definicao(conteudo)
        self._criar_tabela_resultados(conteudo)
        self._criar_painel_resumo(conteudo)
        self._criar_painel_caminho(conteudo)

    def _criar_barra_acoes(self, pai):
        barra = ttk.Frame(pai)
        barra.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        ttk.Label(barra, text="Tipo:", style="Section.TLabel").pack(side="left", padx=(0, 8))
        ttk.Radiobutton(
            barra,
            text="AFD",
            value="AFD",
            variable=self.tipo_selecionado,
            command=self.trocar_tipo,
        ).pack(side="left", padx=(0, 8))
        ttk.Radiobutton(
            barra,
            text="AFN",
            value="AFN",
            variable=self.tipo_selecionado,
            command=self.trocar_tipo,
        ).pack(side="left", padx=(0, 16))

        ttk.Button(
            barra,
            text="Carregar Exemplo",
            command=self.carregar_exemplo,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            barra,
            text="Carregar Aut\u00f4mato JSON",
            command=self.carregar_automato,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            barra,
            text="Carregar Lista de Palavras",
            command=self.carregar_palavras,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(barra, text="Simular", command=self.simular).pack(side="left")

        self.status = ttk.Label(barra, text="Selecione AFD ou AFN e carregue os arquivos.")
        self.status.pack(side="right")

    def _criar_painel_definicao(self, pai):
        painel = ttk.LabelFrame(pai, text="Defini\u00e7\u00e3o formal", padding=14)
        painel.grid(row=1, column=0, sticky="ns", padx=(0, 14))
        painel.columnconfigure(1, weight=1)

        self.campos_definicao = {}
        campos = [
            ("Tipo", "tipo"),
            ("JSON", "json"),
            ("TXT", "txt"),
            ("Q", "Q"),
            ("\u03a3", "Sigma"),
            ("q0", "q0"),
            ("F", "F"),
            ("\u03b4", "delta"),
        ]

        for linha, (rotulo, chave) in enumerate(campos):
            ttk.Label(painel, text=f"{rotulo}:", style="Section.TLabel").grid(
                row=linha, column=0, sticky="nw", pady=7
            )
            valor = ttk.Label(painel, text="-", wraplength=320, justify="left")
            valor.grid(row=linha, column=1, sticky="nw", padx=(10, 0), pady=7)
            self.campos_definicao[chave] = valor

    def _criar_tabela_resultados(self, pai):
        painel = ttk.LabelFrame(pai, text="Resultados", padding=10)
        painel.grid(row=1, column=1, sticky="nsew")
        painel.columnconfigure(0, weight=1)
        painel.rowconfigure(0, weight=1)

        self.tabela = ttk.Treeview(
            painel,
            columns=("palavra", "resultado"),
            show="headings",
            selectmode="browse",
        )
        self.tabela.heading("palavra", text="Palavra")
        self.tabela.heading("resultado", text="Resultado")
        self.tabela.column("palavra", width=300, anchor="w")
        self.tabela.column("resultado", width=160, anchor="center")
        self.tabela.grid(row=0, column=0, sticky="nsew")
        self.tabela.bind("<<TreeviewSelect>>", self.mostrar_caminho_selecionado)

        rolagem = ttk.Scrollbar(painel, orient="vertical", command=self.tabela.yview)
        rolagem.grid(row=0, column=1, sticky="ns")
        self.tabela.configure(yscrollcommand=rolagem.set)

    def _criar_painel_resumo(self, pai):
        painel = ttk.LabelFrame(pai, text="Resumo", padding=10)
        painel.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(14, 0))

        self.resumo_total = ttk.Label(painel, text="Total de palavras: 0")
        self.resumo_total.pack(side="left", padx=(0, 24))
        self.resumo_aceitas = ttk.Label(painel, text="Aceitas: 0")
        self.resumo_aceitas.pack(side="left", padx=(0, 24))
        self.resumo_rejeitadas = ttk.Label(painel, text="Rejeitadas: 0")
        self.resumo_rejeitadas.pack(side="left")

    def _criar_painel_caminho(self, pai):
        painel = ttk.LabelFrame(pai, text="Caminho percorrido", padding=10)
        painel.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))
        painel.columnconfigure(0, weight=1)

        self.caminho_texto = ttk.Label(
            painel,
            text="",
            anchor="nw",
            justify="left",
            wraplength=980,
            font=("Consolas", 11),
        )
        self.caminho_texto.grid(row=0, column=0, sticky="ew")

    def trocar_tipo(self):
        """Limpa a tela ao alternar entre AFD e AFN."""
        self.automato = None
        self.palavras = []
        self.caminhos.clear()
        self.tipo_automato = "-"
        self.nome_arquivo_json = "-"
        self.nome_arquivo_txt = "-"
        self._limpar_definicao_formal()
        self._limpar_resultados()
        self.status.configure(text=f"Tipo selecionado: {self.tipo_selecionado.get()}.")

    def carregar_exemplo(self):
        """Carrega automaticamente o par de exemplo do tipo selecionado."""
        tipo = self.tipo_selecionado.get()
        arquivos = self.ARQUIVOS_EXEMPLO[tipo]
        caminho_automato = self.base_dir / arquivos["automato"]
        caminho_palavras = self.base_dir / arquivos["palavras"]

        try:
            self._definir_automato(caminho_automato)
            self._definir_palavras(caminho_palavras)
            self._limpar_resultados()
            self.status.configure(text=f"Exemplo {tipo} carregado.")
        except (OSError, ValueError, KeyError) as erro:
            messagebox.showerror("Erro ao carregar exemplo", str(erro))

    def carregar_automato(self):
        """Carrega um automato JSON compativel com o tipo selecionado."""
        caminho = filedialog.askopenfilename(
            title="Carregar Aut\u00f4mato JSON",
            filetypes=(("Arquivos JSON", "*.json"), ("Todos os arquivos", "*.*")),
        )

        if not caminho:
            return

        try:
            self._definir_automato(Path(caminho))
            self.palavras = []
            self.nome_arquivo_txt = "-"
            self._mostrar_definicao_formal()
            self._limpar_resultados()
            self.status.configure(text=f"Aut\u00f4mato {self.tipo_automato} carregado.")
        except (OSError, ValueError, KeyError) as erro:
            messagebox.showerror("Erro ao carregar aut\u00f4mato", str(erro))

    def carregar_palavras(self):
        """Carrega a lista de palavras esperada para o tipo selecionado."""
        if self.automato is None:
            messagebox.showwarning(
                "Arquivo incompat\u00edvel",
                "Carregue primeiro um aut\u00f4mato do tipo selecionado.",
            )
            return

        caminho = filedialog.askopenfilename(
            title="Carregar Lista de Palavras",
            filetypes=(("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")),
        )

        if not caminho:
            return

        caminho = Path(caminho)
        esperado = self._nome_arquivo_palavras_esperado()
        if caminho.name != esperado:
            messagebox.showwarning(
                "Arquivo incompat\u00edvel",
                f"O arquivo selecionado n\u00e3o corresponde ao tipo {self.tipo_automato}. "
                f"Use {esperado}.",
            )
            return

        try:
            self._definir_palavras(caminho)
            self._limpar_resultados()
            self._atualizar_status_palavras()
        except OSError as erro:
            messagebox.showerror("Erro ao carregar palavras", str(erro))

    def simular(self):
        """Executa a simulacao usando as classes existentes do simulador."""
        if self.automato is None:
            messagebox.showwarning("Simula\u00e7\u00e3o", "Carregue um aut\u00f4mato JSON antes de simular.")
            return

        if not self.palavras:
            messagebox.showwarning("Simula\u00e7\u00e3o", "Carregue a lista de palavras correta antes de simular.")
            return

        self._limpar_resultados()
        aceitas = 0
        rejeitadas = 0

        for indice, palavra in enumerate(self.palavras):
            simbolo_invalido = self._primeiro_simbolo_invalido(palavra)

            if simbolo_invalido is None:
                aceita = self.automato.processar_palavra(palavra)
                caminho = self.formatar_caminho(self.automato.caminho_palavra(palavra))
            else:
                aceita = False
                caminho = self._formatar_mensagem_simbolo_invalido(simbolo_invalido)

            resultado = "Aceita" if aceita else "Rejeitada"
            palavra_exibida = palavra if palavra != "" else "epsilon"
            item_id = str(indice)

            self.tabela.insert("", "end", iid=item_id, values=(palavra_exibida, resultado))
            self.caminhos[item_id] = caminho

            if aceita:
                aceitas += 1
            else:
                rejeitadas += 1

        self._definir_resumo(len(self.palavras), aceitas, rejeitadas)
        self.status.configure(text="Simula\u00e7\u00e3o conclu\u00edda.")

    def mostrar_caminho_selecionado(self, _evento=None):
        """Mostra o caminho da palavra selecionada na tabela."""
        selecao = self.tabela.selection()

        if selecao:
            self._definir_caminho(self.caminhos.get(selecao[0], ""))

    def _definir_automato(self, caminho):
        automato = self.parser.carregar_automato(caminho)
        tipo_carregado = type(automato).__name__
        tipo_esperado = self.tipo_selecionado.get()

        if tipo_carregado != tipo_esperado:
            raise ValueError(
                f"O automato carregado e {tipo_carregado}, mas o tipo selecionado e {tipo_esperado}."
            )

        self.automato = automato
        self.tipo_automato = tipo_carregado
        self.nome_arquivo_json = caminho.name
        self._mostrar_definicao_formal()

    def _definir_palavras(self, caminho):
        self.palavras = self.parser.carregar_palavras(caminho)
        self.nome_arquivo_txt = caminho.name
        self._mostrar_definicao_formal()

    def _mostrar_definicao_formal(self):
        if self.automato is None:
            self._limpar_definicao_formal()
            return

        definicao = self.automato.definicao_formal()
        self.campos_definicao["tipo"].configure(text=self.tipo_automato)
        self.campos_definicao["json"].configure(text=self.nome_arquivo_json)
        self.campos_definicao["txt"].configure(text=self.nome_arquivo_txt)
        self.campos_definicao["Q"].configure(text=self.formatar_conjunto(definicao["Q"]))
        self.campos_definicao["Sigma"].configure(text=self.formatar_conjunto(definicao["Sigma"]))
        self.campos_definicao["q0"].configure(text=definicao["q0"])
        self.campos_definicao["F"].configure(text=self.formatar_conjunto(definicao["F"]))
        self.campos_definicao["delta"].configure(text=self.formatar_delta(definicao["delta"]))

    def _limpar_definicao_formal(self):
        for campo in self.campos_definicao.values():
            campo.configure(text="-")

    def _limpar_resultados(self):
        self.caminhos.clear()
        self.tabela.delete(*self.tabela.get_children())
        self._definir_caminho("")
        self._definir_resumo(0, 0, 0)

    def _definir_caminho(self, texto):
        self.caminho_texto.configure(text=texto)

    def _definir_resumo(self, total, aceitas, rejeitadas):
        self.resumo_total.configure(text=f"Total de palavras: {total}")
        self.resumo_aceitas.configure(text=f"Aceitas: {aceitas}")
        self.resumo_rejeitadas.configure(text=f"Rejeitadas: {rejeitadas}")

    def _atualizar_status_palavras(self):
        invalidas = sum(
            1 for palavra in self.palavras if self._primeiro_simbolo_invalido(palavra) is not None
        )
        self.status.configure(
            text=f"{len(self.palavras)} palavra(s) de {self.tipo_automato} carregada(s). "
            f"{invalidas} com s\u00edmbolo(s) fora de \u03a3."
        )

    def _nome_arquivo_palavras_esperado(self):
        return f"palavras_{self.tipo_automato.lower()}.txt"

    def _primeiro_simbolo_invalido(self, palavra):
        """Retorna o primeiro simbolo da palavra que nao pertence ao alfabeto."""
        for simbolo in palavra:
            if not self.automato.simbolo_valido(simbolo):
                return simbolo

        return None

    def _formatar_mensagem_simbolo_invalido(self, simbolo):
        alfabeto = self.formatar_conjunto(self.automato.alfabeto)
        return (
            f"S\u00edmbolo inv\u00e1lido: {simbolo} n\u00e3o pertence ao "
            f"alfabeto \u03a3 = {alfabeto}"
        )

    def formatar_delta(self, transicoes):
        """Formata a funcao de transicao delta para a definicao formal."""
        linhas = []

        for estado, simbolo in sorted(transicoes):
            destino = transicoes[(estado, simbolo)]
            destino_formatado = self._formatar_item_caminho(destino)
            linhas.append(f"({estado},{simbolo}) \u2192 {destino_formatado}")

        return "\n".join(linhas)

    def formatar_caminho(self, caminho):
        """Formata o caminho retornado por AFD ou AFN para exibicao."""
        if not caminho:
            return ""

        partes = [self._formatar_item_caminho(caminho[0])]

        for simbolo, destino in caminho[1:]:
            partes.append(f"--{simbolo}--> {self._formatar_item_caminho(destino)}")

        return " ".join(partes)

    def _formatar_item_caminho(self, item):
        if isinstance(item, set):
            return self.formatar_conjunto(item)

        return item

    def formatar_conjunto(self, valores):
        """Formata conjuntos sempre em ordem alfabetica para facilitar a leitura."""
        return "{" + ",".join(sorted(valores)) + "}"
