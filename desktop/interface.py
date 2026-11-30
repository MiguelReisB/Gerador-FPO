"""
    GERADOR DE ARQUIVO PARA IMPORTAÇÃO - FPO (FICHA DE PROGRAMAÇÃO ORÇAMENTÁRIA)

    Feito por Miguel R. B. Reis - Estagiário na SMS de Lagoa da Prata (JUN/2025 - o momento) | Estudante de 
    Ciência da Computação (JAN/2025 - DEZ/2028)
    
    Desenvolvido para automação do processo de geração de produção
    ambulatorial, com objetivo de automatizar a atividade manual de digitação da Ficha 
    de Programação Orçamentária - Secretaria Municipal de Saúde de Lagoa da Prata.
    
    Módulo Python Desktop - Idealizado em: 04/09/2026 | Concluído em: 09/09/2026
    Módulo Web com Pyodide e Repositório Online no GitHub e código aberto - Idealizado em: 05/11/2026 | Aplicação Refatorada e concluída em: 29/11/2026
"""
import webbrowser
import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, font

URL_TUTORIAL = "https://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/instructions.html"
URL_PRIVACIDADE = "https://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/privacy-policy.html"
URL_SITE = "https://miguelreis.is-a.dev/"
URL_GITHUB = "https://github.com/MiguelReisB/Gerador-FPO"

# -------------------------------------------
# Importa a lógica e as constantes necessárias de main.py
from main import (
    gerar_arquivo_fpo,
    padrao_competencia,
    processar_producao,
)

# -------------------------------------------
#Inicia a interface
def iniciar_interface():
    janela = tk.Tk()
    janela.eval('tk::PlaceWindow . center')
    janela.title("Gerador de Arquivos para Importação FPO - SIA/SUS")
    janela.geometry("650x800")
    janela.minsize(350, 630)
    fator_ajuste = tk.StringVar(value="100")

# -------------------------------------------
    # Configuração visual

    estilo = ttk.Style()

    if "vista" in estilo.theme_names():
        estilo.theme_use("vista")

    fonte_padrao = "Segoe UI"

    fonte_normal = font.Font(
        family=fonte_padrao,
        size=9
    )

    fonte_titulo = font.Font(
        family=fonte_padrao,
        size=16,
        weight="bold"
    )

    fonte_pequena = font.Font(
        family=fonte_padrao,
        size=8
    )

    fonte_status = font.Font(
        family=fonte_padrao,
        size=9,
        slant="italic"
    )

    caminho_bpai = tk.StringVar(value="Nenhum arquivo selecionado")
    caminho_bpac = tk.StringVar(value="Nenhum arquivo selecionado")
    caminho_saida = tk.StringVar(
        value="Clique para escolher o local de destino..."
    )

    def abrir_link(url):
        webbrowser.open(url)

# -------------------------------------------
    #Função para selecionar o arquivo BPAI no computador
    def selecionar_bpai():
        caminho = filedialog.askopenfilename(
            title="Selecione o relatório BPAI",
            filetypes=[
                ("Arquivos de Texto/Relatório", "*.txt *.rel *.TXT *.REL"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            caminho_bpai.set(caminho)
            label_status_bpai.config(foreground="#2e7d32")

# -------------------------------------------
    #Função para selecionar o arquivo BPAC no computador
    def selecionar_bpac():
        caminho = filedialog.askopenfilename(
            title="Selecione o relatório BPAC",
            filetypes=[
                ("Arquivos de Texto/Relatório", "*.txt *.rel *.TXT *.REL"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            caminho_bpac.set(caminho)
            label_status_bpac.config(foreground="#2e7d32")

# -------------------------------------------
    #Função para selecionar o nome e local de salvamento do arquivo a ser gerado
    def selecionar_local_salvamento():
        caminho = filedialog.asksaveasfilename(
            title="Salvar arquivo FPO como...",
            defaultextension=".FPO",
            filetypes=[
                ("Arquivo FPO", "*.FPO"),
                ("Arquivo de texto", ".txt"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            caminho_saida.set(caminho)
            label_status_saida.config(foreground="#2e7d32")

# -------------------------------------------
    #Função para validar a competência feita no main.py
    def validar_competencia(comp):
        return re.fullmatch(padrao_competencia, comp)

# -------------------------------------------
    #Função para gerar a produção com base nos arquivos selecionados
    def executar_geracao():
        bpai = (
            caminho_bpai.get()
            if caminho_bpai.get() != "Nenhum arquivo selecionado"
            else None
        )
        bpac = (
            caminho_bpac.get()
            if caminho_bpac.get() != "Nenhum arquivo selecionado"
            else None
        )
        competencia = entrada_competencia.get().strip()
        destino = caminho_saida.get()
        fator = fator_ajuste.get().strip()

        # Validações e tratamento de erros
        if not bpai and not bpac:
            messagebox.showerror(
                "Erro de Validação",
                "Selecione pelo menos um relatório (BPAI ou BPAC).",
            )
            return

        if not validar_competencia(competencia):
            messagebox.showerror(
                "Erro de Validação",
                "Competência inválida!\nInforme no formato AAAAMM (Ex: 202607).",
            )
            entrada_competencia.focus()
            return

        if (
            destino == "Clique para escolher o local de destino..."
            or not destino
        ):
            messagebox.showerror(
                "Erro de Validação",
                "Selecione o local e o nome do arquivo FPO de destino.",
            )
            return

        # Animação da Barra de Progresso
        barra_progresso.start(10)
        status_label.config(
            text="Processando arquivos...", foreground="#0288d1"
        )
        janela.update_idletasks()

        try:
            # Processamento
            producoes = processar_producao(bpai, bpac, fator)

            if not producoes:
                raise ValueError(
                    "Nenhuma produção válida foi encontrada nos arquivos selecionados."
                )

            quantidade_registros = gerar_arquivo_fpo(
                destino, competencia, producoes
            )

            total_cnes = len(producoes)
            lbl_resumo_cnes.config(text=str(total_cnes))
            lbl_resumo_registros.config(text=str(quantidade_registros))
            lbl_resumo_arquivo.config(text=os.path.basename(destino))

            card_resumo.pack(fill="x", padx=15, pady=10)

            status_label.config(
                text="Processamento concluído com sucesso!",
                foreground="#2e7d32",
            )

            #Mensagem de sucesso
            messagebox.showinfo(
                "Sucesso",
                f"Arquivo FPO gerado com sucesso!\n\n"
                f"Local: {destino}\n"
                f"Estabelecimentos (CNES): {total_cnes}\n"
                f"Linhas Geradas: {quantidade_registros}",
            )

        #Captação de possíveis erros
        except OSError as erro:
            status_label.config(
                text="Erro ao salvar arquivo. Feche esta janela e tente novamente.", foreground="#d32f2f"
            )
            messagebox.showerror(
                "Erro de Leitura/Escrita",
                f"Ocorreu um erro no sistema de arquivos:\n{erro}",
            )

        except ValueError as erro:
            status_label.config(
                text="Erro de validação nos dados.", foreground="#d32f2f"
            )
            messagebox.showerror("Erro nos Dados", str(erro))

        finally:
            barra_progresso.stop()

# -------------------------------------------
#Componentes da interface
    # Cabeçalho
    frame_header = ttk.Frame(janela, padding=15)
    frame_header.pack(fill="x")
    ttk.Label(
        frame_header,
        text="Gerador de Importação FPO",
        font=fonte_titulo,
    ).pack(side="left", anchor="w")

    btn = ttk.Button(
    frame_header,
    text="COMO USAR",
    command=lambda: abrir_link(URL_TUTORIAL)
    )
    btn.pack(side="right", anchor="e")
    btn.pack(side="right", anchor="e")

    ttk.Separator(janela, orient="horizontal").pack(fill="x", padx=15)

# -------------------------------------------
    # Painel Principal
    frame_corpo = ttk.Frame(janela, padding=15)
    frame_corpo.pack(fill="both", expand=True)

    # Grupo 1: Seleção de Arquivos
    grupo_arquivos = ttk.LabelFrame(
        frame_corpo, text=" 1. Relatórios de Origem ", padding=10
    )
    grupo_arquivos.pack(fill="x", pady=(0, 10))

# -------------------------------------------
    # Botão BPAI
    frame_bpai = ttk.Frame(grupo_arquivos)
    frame_bpai.pack(fill="x", pady=2)
    ttk.Button(
        frame_bpai, text="Buscar BPAI", command=selecionar_bpai, width=15
    ).pack(side="left")
    label_status_bpai = ttk.Label(
        frame_bpai,
        textvariable=caminho_bpai,
        foreground="gray",
        font=fonte_pequena,
    )
    label_status_bpai.pack(side="left", padx=10)

# -------------------------------------------
    # Botão BPAC
    frame_bpac = ttk.Frame(grupo_arquivos)
    frame_bpac.pack(fill="x", pady=2)
    ttk.Button(
        frame_bpac, text="Buscar BPAC", command=selecionar_bpac, width=15
    ).pack(side="left")
    label_status_bpac = ttk.Label(
        frame_bpac,
        textvariable=caminho_bpac,
        foreground="gray",
        font=fonte_pequena,
    )
    label_status_bpac.pack(side="left", padx=10)

# -------------------------------------------
    # Grupo 2: Parâmetros e Destino
    grupo_config = ttk.LabelFrame(
        frame_corpo, text=" 2. Configurações de Saída ", padding=10
    )
    grupo_config.pack(fill="x", pady=10)

# -------------------------------------------
    # Competência
    ttk.Label(grupo_config, text="Competência (AAAAMM):").pack(anchor="w")
    entrada_competencia = ttk.Entry(grupo_config, width=16)
    entrada_competencia.pack(anchor="w", pady=(2, 10))

# -------------------------------------------
    # Fator de Ajuste

    ttk.Label(
    grupo_config,
    text="Aplicar fator de ajuste (%):"
    ).pack(anchor="w")

    frame_fatores = ttk.Frame(grupo_config)
    frame_fatores.pack(fill="x", pady=(5, 5))

    for percentual in ("50", "75", "80", "90", "95", "100", "110", "125", "150"):
        ttk.Radiobutton(
            frame_fatores,
            text=f"{percentual}%",
            value=percentual,
            variable=fator_ajuste
        ).pack(side="left", padx=(0, 8))

        entrada_fator = ttk.Entry(
        grupo_config,
        textvariable=fator_ajuste,
        width=16
        )
    ttk.Label(
    grupo_config,
    text="Ou informe outro percentual:"
    ).pack(anchor="w", pady=(5, 0))

    entrada_fator.pack(anchor="w", pady=(2, 5))

    ttk.Label(
    grupo_config,
    text="Utilize 100% para manter as quantidades originais.",
    font=fonte_pequena,
    foreground="gray"
    ).pack(anchor="w")

# -------------------------------------------
    # Salvar Como
    ttk.Label(grupo_config, text="Arquivo FPO de Destino:").pack(anchor="w")
    frame_destino = ttk.Frame(grupo_config)
    frame_destino.pack(fill="x", pady=2)
    ttk.Button(
        frame_destino,
        text="Salvar Como...",
        command=selecionar_local_salvamento,
        width=15,
    ).pack(side="left")
    label_status_saida = ttk.Label(
        frame_destino,
        textvariable=caminho_saida,
        foreground="gray",
        font=fonte_pequena,
    )
    label_status_saida.pack(side="left", padx=10)

# -------------------------------------------
    # Botão de Gerar Arquivo
    btn_gerar = ttk.Button(
        frame_corpo, text="GERAR ARQUIVO FPO", command=executar_geracao
    )
    btn_gerar.pack(fill="x", pady=15)

# -------------------------------------------
    # Grupo 3: Progresso e Status
    barra_progresso = ttk.Progressbar(frame_corpo, mode="indeterminate")
    barra_progresso.pack(fill="x", pady=(5, 2))

    status_label = ttk.Label(
    frame_corpo,
    text="Aguardando início do processamento...",
    font=fonte_status,
    foreground="gray",
    )
    status_label.pack(anchor="w")

# -------------------------------------------
    # Grupo 4: Resumo Visual (Inicia Oculto)
    card_resumo = ttk.LabelFrame(
        frame_corpo, text=" Resumo da Geracão ", padding=10
    )

    frame_grid_resumo = ttk.Frame(card_resumo)
    frame_grid_resumo.pack(fill="x")

    ttk.Label(
        frame_grid_resumo,
        text="Estabelecimentos (CNES):",
        font=(fonte_padrao, 9, "bold"),
    ).grid(row=0, column=0, sticky="w", pady=2)
    lbl_resumo_cnes = ttk.Label(
        frame_grid_resumo,
        text="0",
        font=fonte_normal
    )
    lbl_resumo_cnes.grid(row=0, column=1, sticky="w", padx=10)

    ttk.Label(
        frame_grid_resumo,
        text="Linhas/Registros FPO:",
        font=(fonte_padrao, 9, "bold"),
    ).grid(row=1, column=0, sticky="w", pady=2)
    lbl_resumo_registros = ttk.Label(
        frame_grid_resumo, text="0", font=fonte_normal
    )
    lbl_resumo_registros.grid(row=1, column=1, sticky="w", padx=10)

    ttk.Label(
        frame_grid_resumo, text="Arquivo Gerado:", font=(fonte_padrao, 9, "bold")
    ).grid(row=2, column=0, sticky="w", pady=2)
    lbl_resumo_arquivo = ttk.Label(
        frame_grid_resumo, text="-", font=fonte_normal, foreground="#2e7d32"
    )
    lbl_resumo_arquivo.grid(row=2, column=1, sticky="w", padx=10)

    # Rodapé
    ttk.Separator(janela, orient="horizontal").pack(
        side="bottom", fill="x", padx=15
    )

    frame_footer = ttk.Frame(janela, padding=(5, 4))
    frame_footer.pack(side="bottom", fill="x")

    ttk.Button(
        frame_footer,
        text="Política de Privacidade",
        command=lambda: abrir_link(URL_PRIVACIDADE)
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_footer,
        text="Conheça o criador",
        command=lambda: abrir_link(URL_SITE)
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_footer,
        text="Código Fonte",
        command=lambda: abrir_link(URL_GITHUB)
    ).pack(side="left", padx=5)

    ttk.Label(
            frame_footer,
            text="Versão 1.0    |   Viva o SUS  ",
            font=fonte_status,
        ).pack(side="right", anchor="w")

    janela.mainloop()

# -------------------------------------------
if __name__ == "__main__":
    iniciar_interface()
