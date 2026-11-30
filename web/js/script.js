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

function verificarDispositivo() {
    const dispositivoMovel =
        /Android|iPhone|iPad|iPod|Windows Phone|Mobile/i.test(
            navigator.userAgent
        );

    if (dispositivoMovel) {
        document.body.innerHTML = `
            <main class="bloqueio-dispositivo">
                <h1>Dispositivo não compatível</h1>
                <p>
                    O Gerador FPO foi desenvolvido para utilização
                    em computadores.
                </p>
                <p>
                    Acesse novamente utilizando um computador.
                </p>
            </main>
        `;

        return false;
    }

    return true;
}

let worker = null;
let ambientePronto = false;
let arquivoGerado = null;

// -------------------------------------------
// ELEMENTOS DA INTERFACE

const inputBPAI = document.getElementById("arquivo-bpai");
const inputBPAC = document.getElementById("arquivo-bpac");
const inputCompetencia = document.getElementById("competencia");

const btnGerar = document.getElementById("btn-gerar");
const btnDownload = document.getElementById("btn-download");

const inputFator = document.getElementById("fator-ajuste");
const botoesFator = document.querySelectorAll(".btn-fator");

const status = document.getElementById("status");
const resultado = document.getElementById("resultado");

// -------------------------------------------
// ATUALIZAÇÃO DO STATUS

function atualizarStatus(mensagem, tipo = "info") {
    status.textContent = mensagem;
    status.className = `status ${tipo}`;
}

// -------------------------------------------
// FATOR DE AJUSTE

function atualizarBotoesFator(valor) {
    botoesFator.forEach(botao => {
        const selecionado = botao.dataset.fator === valor;
        botao.classList.toggle("selecionado", selecionado);
    });
}

botoesFator.forEach(botao => {
    botao.addEventListener("click", () => {
        const valor = botao.dataset.fator;
        inputFator.value = valor;
        atualizarBotoesFator(valor);
    });
});

inputFator.addEventListener("input", () => {
    atualizarBotoesFator(inputFator.value);
});

// -------------------------------------------
// INICIALIZAÇÃO DO WORKER / PYODIDE

function inicializarAmbiente() {
    if (!verificarDispositivo()) {
    throw new Error("Acesso bloqueado: dispositivo não compatível.");
}
    const loadingScreen = document.getElementById("loading-screen");
    const loadingError = document.getElementById("loading-error");

    worker = new Worker("js/worker.js", { type: "module" });

    worker.onmessage = (event) => {
        const { tipo, mensagem, dados, erro } = event.data;

        switch (tipo) {
            case "STATUS":
                atualizarStatus(mensagem);
                break;

            case "PRONTO":
                ambientePronto = true;
                btnGerar.disabled = false;
                loadingScreen.classList.add("oculto");
                atualizarStatus("Ambiente pronto. Selecione seus relatórios.", "success");
                break;

            case "ERRO_INIT":
                console.error(erro);
                atualizarStatus(
                    "Não foi possível inicializar o processamento. Atualize a página e tente novamente.",
                    "error"
                );
                loadingScreen.classList.add("erro");
                document.getElementById("loading-message").textContent =
                    "Falha ao carregar o ambiente de processamento.";
                loadingError.hidden = false;
                break;

            case "CONCLUIDO":
                arquivoGerado = dados.conteudo;
                document.getElementById("total-cnes").textContent = dados.total_cnes;
                document.getElementById("total-registros").textContent = dados.total_registros;
                resultado.hidden = false;
                btnGerar.disabled = false;
                atualizarStatus("Arquivo FPO gerado com sucesso!", "success");
                break;

            case "ERRO_PROCESSAMENTO":
                console.error(erro);
                btnGerar.disabled = false;
                atualizarStatus(`Erro no processamento: ${erro}`, "error");
                break;
        }
    };

    worker.onerror = (erro) => {
        console.error("Erro fatal no Worker:", erro);
        loadingScreen.classList.add("erro");
        loadingError.hidden = false;
    };

    const baseCore = window.location.pathname.includes("/web/") ? "../core" : "core";

    worker.postMessage({
        tipo: "INICIALIZAR",
        payload: {
            urlInit: new URL(`${baseCore}/__init__.py`, window.location.href).href,
            urlProcessamento: new URL(`${baseCore}/processamento.py`, window.location.href).href
        }
    });
}

// -------------------------------------------
// LEITURA E PROCESSAMENTO DOS RELATÓRIOS

async function lerArquivo(input) {
    if (!input.files.length) return null;
    return await input.files[0].text();
}

async function executarGeracao() {
    if (!ambientePronto) {
        atualizarStatus("O ambiente Python ainda não está pronto.", "error");
        return;
    }

    const arquivoBPAI = inputBPAI.files[0];
    const arquivoBPAC = inputBPAC.files[0];
    const competencia = inputCompetencia.value.trim();
    const fatorAjuste = inputFator.value.trim().replace(",", ".");

    if (!arquivoBPAI && !arquivoBPAC) {
        atualizarStatus("Selecione pelo menos um relatório BPAI ou BPAC.", "error");
        return;
    }

    if (!/^\d{4}(0[1-9]|1[0-2])$/.test(competencia)) {
        atualizarStatus("Competência inválida. Utilize o formato AAAAMM.", "error");
        inputCompetencia.focus();
        return;
    }

    if (fatorAjuste === "" || !Number.isFinite(Number(fatorAjuste)) || Number(fatorAjuste) < 0) {
        atualizarStatus("Fator de ajuste inválido. Informe um percentual não negativo.", "error");
        inputFator.focus();
        return;
    }

    btnGerar.disabled = true;
    resultado.hidden = true;
    arquivoGerado = null;

    atualizarStatus("Lendo os relatórios selecionados...");

    try {
        const conteudoBPAI = await lerArquivo(inputBPAI);
        const conteudoBPAC = await lerArquivo(inputBPAC);

        worker.postMessage({
            tipo: "PROCESSAR",
            payload: {
                conteudoBPAI,
                conteudoBPAC,
                competencia,
                fatorAjuste
            }
        });
    } catch (erro) {
        console.error(erro);
        btnGerar.disabled = false;
        atualizarStatus("Erro ao ler os arquivos selecionados.", "error");
    }
}

// -------------------------------------------
// DOWNLOAD DO ARQUIVO FPO

function baixarArquivo() {
    if (!arquivoGerado) {
        atualizarStatus("Nenhum arquivo foi gerado para download.", "error");
        return;
    }

    const competencia = inputCompetencia.value.trim();
    const blob = new Blob([arquivoGerado], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");
    link.href = url;
    link.download = `FPO_${competencia}.FPO`;

    document.body.appendChild(link);
    link.click();
    link.remove();

    URL.revokeObjectURL(url);
}

// -------------------------------------------
// EVENTOS E INICIALIZAÇÃO

btnGerar.addEventListener("click", executarGeracao);
btnDownload.addEventListener("click", baixarArquivo);

inicializarAmbiente();
