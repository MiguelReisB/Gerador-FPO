/*
    GERADOR DE ARQUIVO PARA IMPORTAÇÃO - FPO (FICHA DE PROGRAMAÇÃO ORÇAMENTÁRIA)

    Feito por Miguel R. B. Reis - Estagiário na SMS de Lagoa da Prata (JUN/2025 - o momento) | Estudante de 
    Ciência da Computação (JAN/2025 - DEZ/2028)
    
    Desenvolvido para automação do processo de geração de produção
    ambulatorial, com objetivo de automatizar a atividade manual de digitação da Ficha 
    de Programação Orçamentária - Secretaria Municipal de Saúde de Lagoa da Prata.
    
    Módulo Python Desktop - Idealizado em: 04/09/2026 | Concluído em: 09/09/2026
    Módulo Web com Pyodide e Repositório Online no GitHub e código aberto - Idealizado em: 05/11/2026 | Aplicação Refatorada e concluída em: 29/11/2026
*/

import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";

let pyodide = null;

async function carregarArquivoPython(url) {
    const resposta = await fetch(url);
    if (!resposta.ok) {
        throw new Error(`Não foi possível carregar (${resposta.status}): ${url}`);
    }
    return await resposta.text();
}

self.onmessage = async (event) => {
    const { tipo, payload } = event.data;

    if (tipo === "INICIALIZAR") {
        try {
            self.postMessage({ tipo: "STATUS", mensagem: "Carregando ambiente Python..." });

            pyodide = await loadPyodide({
                indexURL: "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/"
            });

            self.postMessage({ tipo: "STATUS", mensagem: "Carregando núcleo de processamento..." });
            const initPython = await carregarArquivoPython(payload.urlInit);
            const processamentoPython = await carregarArquivoPython(payload.urlProcessamento);

            pyodide.FS.mkdirTree("/home/pyodide/core");
            pyodide.FS.writeFile("/home/pyodide/core/__init__.py", initPython);
            pyodide.FS.writeFile("/home/pyodide/core/processamento.py", processamentoPython);

            pyodide.runPython(`
import sys
sys.path.insert(0, "/home/pyodide")
from core.processamento import processar_producao, gerar_conteudo_fpo
            `);

            self.postMessage({ tipo: "PRONTO" });
        } catch (erro) {
            self.postMessage({
                tipo: "ERRO_INIT",
                erro: erro.message || String(erro)
            });
        }
    }

    if (tipo === "PROCESSAR") {
        try {
            self.postMessage({ tipo: "STATUS", mensagem: "Processando produção com Python..." });

            pyodide.globals.set("conteudo_bpai_js", payload.conteudoBPAI || "");
            pyodide.globals.set("conteudo_bpac_js", payload.conteudoBPAC || "");
            pyodide.globals.set("competencia_js", payload.competencia);
            pyodide.globals.set("fator_ajuste_js", payload.fatorAjuste);

            try {
                const resposta = pyodide.runPython(`
import json

producoes = processar_producao(
    conteudo_bpai_js or None,
    conteudo_bpac_js or None,
    fator_ajuste_js
)

conteudo_fpo, quantidade_registros = gerar_conteudo_fpo(
    competencia_js,
    producoes
)

json.dumps({
    "conteudo": conteudo_fpo,
    "total_cnes": len(producoes),
    "total_registros": quantidade_registros
})
                `);

                self.postMessage({
                    tipo: "CONCLUIDO",
                    dados: JSON.parse(resposta)
                });
            } finally {
                pyodide.runPython(`
del conteudo_bpai_js
del conteudo_bpac_js
del competencia_js
del fator_ajuste_js
                `);
            }
        } catch (erro) {
            const mensagem = String(erro).trim().split("\n").pop();
            self.postMessage({
                tipo: "ERRO_PROCESSAMENTO",
                erro: mensagem
            });
        }
    }
};
