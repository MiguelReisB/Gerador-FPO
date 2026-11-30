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

import re
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# -------------------------------------------
# CONSTANTES

padrao_procedimento = r"\d{2}\.\d{2}\.\d{2}\.\d{3}-\d"
padrao_competencia = r"\d{4}(0[1-9]|1[0-2])"

cod_financiamento = "2"
cod_apuracao = "4"
valores_padroes = "0" * 30


# -------------------------------------------
# EXTRAÇÃO E VALIDAÇÃO

def extrair_procedimento_e_qtd(texto_procedimento, texto_qtd):
    procedimento = texto_procedimento.replace(".", "").replace("-", "")[:-1]
    quantidade = int(texto_qtd)

    if len(procedimento) != 9:
        raise ValueError(f"Código de procedimento inválido: {texto_procedimento}")

    if quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")

    return procedimento, quantidade


def validar_cnes(cnes):
    if not re.fullmatch(r"\d{7}", cnes):
        raise ValueError(f"CNES inválido no relatório: {cnes}")

    return cnes


# -------------------------------------------
# GERAÇÃO DOS REGISTROS

def gerar_registro_fpo(competencia, cnes, procedimento, quantidade):
    if not re.fullmatch(padrao_competencia, competencia):
        raise ValueError("Competência inválida. Utilize o formato AAAAMM.")

    if not re.fullmatch(r"\d{7}", cnes):
        raise ValueError(f"CNES inválido: {cnes}")

    if not re.fullmatch(r"\d{9}", procedimento):
        raise ValueError(f"Procedimento inválido: {procedimento}")

    if quantidade < 0 or quantidade > 99999999:
        raise ValueError(
            f"Quantidade fora do limite permitido para o FPO: {quantidade}"
        )

    registro_fpo = (
        f"{competencia}"
        f"{cnes}"
        f"{procedimento}"
        f"{cod_financiamento}"
        f"{cod_apuracao}"
        f"{quantidade:08d}"
        f"{valores_padroes}"
    )

    if len(registro_fpo) != 62:
        raise ValueError(
            f"Registro FPO inválido: esperado 62 caracteres, "
            f"obtido {len(registro_fpo)}."
        )

    return registro_fpo


# -------------------------------------------
# AGRUPAMENTO DA PRODUÇÃO

def adicionar_producao(producoes, cnes, procedimento, quantidade):
    if cnes not in producoes:
        producoes[cnes] = {}

    quantidade_atual = producoes[cnes].get(procedimento, 0)
    producoes[cnes][procedimento] = quantidade_atual + quantidade

# -------------------------------------------
# FATOR DE AJUSTE

def validar_fator_ajuste(fator_ajuste):
    try:
        fator = Decimal(str(fator_ajuste).strip().replace(",", "."))

    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(
            "Fator de ajuste inválido. Informe um percentual numérico."
        )

    if not fator.is_finite() or fator < 0:
        raise ValueError(
            "O fator de ajuste deve ser um número válido e não negativo."
        )

    return fator

def aplicar_fator_ajuste(producoes, fator_ajuste=100):
    fator = validar_fator_ajuste(fator_ajuste)

    producoes_ajustadas = {}

    for cnes, procedimentos in producoes.items():
        producoes_ajustadas[cnes] = {}

        for procedimento, quantidade in procedimentos.items():
            quantidade_ajustada = (
                Decimal(quantidade) * fator / Decimal("100")
            ).quantize(Decimal("1"), rounding=ROUND_HALF_UP)

            quantidade_ajustada = int(quantidade_ajustada)

            if quantidade_ajustada > 99999999:
                raise ValueError(
                    f"Quantidade ajustada ultrapassa o limite do FPO: "
                    f"CNES {cnes}, procedimento {procedimento}."
                )

            producoes_ajustadas[cnes][procedimento] = quantidade_ajustada

    return producoes_ajustadas

# -------------------------------------------
# LEITURA DO BPAI

def ler_bpai(conteudo):
    producoes = {}
    encontrou_producao = False

    if "RELATORIO DE BPA INDIVIDUALIZADO" not in conteudo[:2000].upper():
        raise ValueError(
            "O arquivo selecionado no campo BPAI não é um relatório "
            "de BPA Individualizado."
        )

    cnes = None

    for linha in conteudo.splitlines():
        linha_limpa = linha.strip()

        if "CNES" in linha_limpa and ":" in linha_limpa:
            partes_cnes = linha_limpa.split(":")

            if len(partes_cnes) > 1:
                cnes = validar_cnes(partes_cnes[1].strip().split()[0])

            continue

        partes = linha_limpa.split()

        for i, parte in enumerate(partes):
            if re.fullmatch(padrao_procedimento, parte):
                if not cnes:
                    break

                for pos in range(i + 1, len(partes)):
                    if partes[pos].isdigit():
                        procedimento, quantidade = extrair_procedimento_e_qtd(
                            parte, partes[pos]
                        )

                        adicionar_producao(
                            producoes, cnes, procedimento, quantidade
                        )

                        encontrou_producao = True
                        break

                break

    if not encontrou_producao:
        raise ValueError(
            "Nenhuma produção válida foi encontrada no arquivo BPAI."
        )

    return producoes


# -------------------------------------------
# LEITURA DO BPAC

def ler_bpac(conteudo):
    producoes = {}
    encontrou_producao = False

    if "RELATORIO DE PRODUCAO AMBULATORIAL" not in conteudo[:2000].upper():
        raise ValueError(
            "O arquivo selecionado no campo BPAC não é um relatório "
            "de BPA Consolidado."
        )

    cnes = None

    for linha in conteudo.splitlines():
        linha_limpa = linha.strip()

        if "CNES" in linha_limpa and ":" in linha_limpa:
            partes_cnes = linha_limpa.split(":")

            if len(partes_cnes) > 1:
                cnes = validar_cnes(partes_cnes[1].strip().split()[0])

            continue

        partes = linha_limpa.split()

        for i, parte in enumerate(partes):
            if re.fullmatch(padrao_procedimento, parte):
                if not cnes:
                    break

                numeros_encontrados = []

                for pos in range(i + 1, len(partes)):
                    if partes[pos].isdigit():
                        numeros_encontrados.append(partes[pos])

                if len(numeros_encontrados) >= 3:
                    qtd_str = numeros_encontrados[2]

                elif len(numeros_encontrados) >= 1:
                    qtd_str = numeros_encontrados[-1]

                else:
                    break

                procedimento, quantidade = extrair_procedimento_e_qtd(
                    parte, qtd_str
                )

                adicionar_producao(
                    producoes, cnes, procedimento, quantidade
                )

                encontrou_producao = True
                break

    if not encontrou_producao:
        raise ValueError(
            "Nenhuma produção válida foi encontrada no arquivo BPAC."
        )

    return producoes


# -------------------------------------------
# CONSOLIDAÇÃO DOS RELATÓRIOS

def juntar_producoes(producoes_bpai, producoes_bpac):
    producoes = {}

    for origem in (producoes_bpai, producoes_bpac):
        for cnes, procedimentos in origem.items():
            for procedimento, quantidade in procedimentos.items():
                adicionar_producao(
                    producoes, cnes, procedimento, quantidade
                )

    return producoes


# -------------------------------------------
# PROCESSAMENTO DOS CONTEÚDOS

def processar_producao(
    conteudo_bpai=None,
    conteudo_bpac=None,
    fator_ajuste=100
):
    producoes_bpai = ler_bpai(conteudo_bpai) if conteudo_bpai else {}
    producoes_bpac = ler_bpac(conteudo_bpac) if conteudo_bpac else {}

    producoes = juntar_producoes(producoes_bpai, producoes_bpac)

    if not producoes:
        raise ValueError("Nenhuma produção válida foi encontrada.")

    producoes = aplicar_fator_ajuste(producoes, fator_ajuste)

    return producoes


# -------------------------------------------
# GERAÇÃO DO CONTEÚDO FPO

def gerar_conteudo_fpo(competencia, producoes):
    if not re.fullmatch(padrao_competencia, competencia):
        raise ValueError("Competência inválida. Utilize o formato AAAAMM.")

    registros = []

    for cnes, procedimentos in producoes.items():
        for procedimento, quantidade in procedimentos.items():
            registro = gerar_registro_fpo(
                competencia, cnes, procedimento, quantidade
            )

            registros.append(registro)

    conteudo_fpo = "\n".join(registros)

    if conteudo_fpo:
        conteudo_fpo += "\n"

    return conteudo_fpo, len(registros)
