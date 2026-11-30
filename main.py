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

from core.processamento import (
    padrao_competencia,
    ler_bpai as processar_bpai,
    ler_bpac as processar_bpac,
    processar_producao as processar_conteudos,
    gerar_conteudo_fpo,
)


def ler_bpai(arquivo):
    with open(arquivo, "r", encoding="utf-8", errors="ignore") as entrada:
        return processar_bpai(entrada.read())


def ler_bpac(arquivo):
    with open(arquivo, "r", encoding="utf-8", errors="ignore") as entrada:
        return processar_bpac(entrada.read())


def processar_producao(arquivo_bpai=None, arquivo_bpac=None, fator_ajuste=100   ):
    conteudo_bpai = None
    conteudo_bpac = None

    if arquivo_bpai:
        with open(arquivo_bpai, "r", encoding="utf-8", errors="ignore") as entrada:
            conteudo_bpai = entrada.read()

    if arquivo_bpac:
        with open(arquivo_bpac, "r", encoding="utf-8", errors="ignore") as entrada:
            conteudo_bpac = entrada.read()

    return processar_conteudos(conteudo_bpai, conteudo_bpac, fator_ajuste)


def gerar_arquivo_fpo(arquivo_saida, competencia, producoes):
    conteudo, quantidade_registros = gerar_conteudo_fpo(
        competencia, producoes
    )

    with open(arquivo_saida, "w", encoding="utf-8") as saida:
        saida.write(conteudo)

    return quantidade_registros
