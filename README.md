<div align="center">
<img src="web/assets/logoGeradorFPOWhiteNoBG.png" 
     srcset="assets/logoGeradorFPOBlackNoBG.png 1x (prefers-color-scheme: light), 
            assets/logoGeradorFPOWhiteNoBG.png  1x (prefers-color-scheme: dark)" 
     alt="Logo Gerador FPO - SIA/SUS" width="800" height="auto">
</div>

<h1 align="center">Gerador FPO - SIA / SUS</h1>

*Digitação manual das Fichas de Programação Orçamentária para cada estabelecimento individualmente?*
**Nunca mais!**

# Gerador FPO

**Ferramenta independente para automação da formatação de arquivos de importação da Ficha de Programação Orçamentária (FPO), a partir de relatórios de produção ambulatorial BPAI e BPAC.**

O Gerador FPO automatiza a organização e a formatação das informações de produção ambulatorial, facilitando a preparação dos arquivos utilizados no processo de importação para o sistema FPO.

## Acesso rápido

| Recurso | Acesso |
|---|---|
| **Gerador FPO Web** | [Acessar a ferramenta diretamente pelo navegador](https://XXX/) |
| **Gerador FPO Windows** | [Baixar executável do programa](https://XXX/) |
| **Tutorial de utilização** | [Consultar intruções de uso](https://XXX/pages/instructions.html) |
| **Política de Privacidade** | [Consultar a política de privacidade](https://XXX/pages/privacy-policy.html) |

## Funcionalidades

- Processamento de relatórios BPA Individualizado (BPAI).
- Processamento de relatórios BPA Consolidado (BPAC).
- Agrupamento e consolidação das quantidades por CNES e procedimento.
- Geração de arquivo no formato utilizado para importação na FPO.
- Configuração da competência no formato AAAAMM.
- Aplicação de fator de ajuste percentual sobre as quantidades processadas.
- Download do arquivo FPO gerado.
- Processamento local por meio do navegador, utilizando Python com Pyodide.

## Como utilizar

1. Acesse o [Gerador FPO](https://SEU-DOMINIO/).
2. Selecione pelo menos um relatório de origem (BPAI ou BPAC).
3. Informe a competência desejada no formato AAAAMM.
4. Selecione o fator de ajuste percentual.
5. Clique em **Gerar arquivo FPO**.
6. Após a conclusão do processamento, faça o download do arquivo gerado.
7. Confira o resultado e realize os procedimentos de validação e importação no sistema FPO.

Para instruções detalhadas, consulte o [Tutorial de Utilização](https://XXX/pages/instructions.html).

## Download e instalação (Windows)

O Gerador FPO também está disponível em uma versão executável para Windows (`.exe`), permitindo utilizar a ferramenta sem precisar instalar Python ou configurar um ambiente de desenvolvimento.

### Como baixar

1. Acesse a página de [Releases do Gerador FPO](XXX).
2. Localize a versão mais recente disponibilizada.
3. Na seção **Assets**, procure pelo arquivo `GeradorFPO.exe`.
4. Clique no arquivo para iniciar o download.
5. Aguarde a conclusão e localize o executável na pasta de downloads do computador.

### Como executar

1. Localize o arquivo `GeradorFPO.exe`.
2. Dê dois cliques sobre ele para iniciar o programa.
     1. Caso o Windows exiba um aviso de segurança, verifique se o arquivo foi baixado da página oficial de Releases do projeto antes de decidir se deseja executá-lo.
4. Após a abertura, utilize a interface para selecionar os relatórios BPAI ou BPAC, informar a competência e configurar o fator de ajuste.
5. Gere e salve o arquivo FPO conforme as instruções apresentadas na ferramenta.

**Tudo local. Tudo seguro**

## Processamento e privacidade

O processamento dos relatórios é realizado localmente no navegador do usuário, por meio do ambiente Python disponibilizado pelo [Pyodide](https://github.com/pyodide/pyodide).

Os arquivos selecionados são utilizados pelo próprio navegador durante a execução da ferramenta, sem necessidade de envio do conteúdo dos relatórios para um servidor externo.

Para mais informações, consulte a [Política de Privacidade](https://XXX/pages/privacy-policy.html).

## Finalidade do fator de ajuste

O Gerador FPO disponibiliza a possibilidade de aplicar um percentual de ajuste aos quantitativos consolidados dos relatórios BPAI e BPAC.

Esse recurso permite simular diferentes cenários de planejamento a partir dos dados históricos de produção, auxiliando a análise e a elaboração de propostas de programação físico-orçamentária.

O percentual aplicado não representa uma recomendação automática de programação, tampouco substitui a avaliação técnica e a aprovação dos responsáveis pela gestão.

## Aviso de responsabilidade e isenção de vínculo oficial

Este projeto é uma ferramenta independente, de caráter estritamente técnico e operacional, e não possui vínculo institucional, parceria, aprovação ou homologação pelo Ministério da Saúde ou pelo DATASUS.

Sua finalidade limita-se à automação da leitura, consolidação e formatação de dados para geração de arquivos no layout de importação da Ficha de Programação Orçamentária (FPO).

O sistema não realiza validação orçamentária, análise de contratos, avaliação da capacidade instalada dos estabelecimentos ou aprovação da programação físico-orçamentária.

A utilização dos dados de produção como referência para planejamento não substitui a análise técnica necessária à definição das metas. Os quantitativos programados devem ser avaliados conforme a capacidade operacional do estabelecimento, os contratos ou convênios vigentes, a programação pactuada e os recursos financeiros disponíveis.

A conferência dos valores, a validação da programação e a obtenção da aprovação junto ao gestor municipal ou estadual competente são de responsabilidade dos usuários e dos respectivos responsáveis pela gestão.

Após a importação, o usuário deve obrigatoriamente conferir os resultados e os relatórios de crítica emitidos pelo sistema oficial, verificando possíveis inconsistências antes de considerar a programação concluída.

**O arquivo gerado pelo projeto não representa uma programação aprovada nem garante sua aceitação pelo sistema oficial.**

**Nota:** *A aplicação não aplica valores incrementais aos procedimentos, tarefa delegada exclusivamente ao próprio sistema federal FPO conforme cadastro prévio e habilitação do estabelecimento de saúde.*


## Tecnologias utilizadas

- **Python:** processamento e geração dos arquivos.
- **Pyodide:** execução do Python diretamente no navegador.
- **JavaScript:** integração entre a interface e o ambiente Python.
- **HTML5 e CSS3:** estrutura e apresentação da interface.
- **GitHub Pages:** hospedagem da versão web.

## Documentação

- [Abrir o Gerador FPO](https://SEU-DOMINIO/)
- [Acessar o Tutorial de Utilização](https://SEU-DOMINIO/pages/instructions.html)
- [Ler a Política de Privacidade](https://SEU-DOMINIO/pages/privacy-policy.html)

## Licença
MIT - [Ver licença](LICENSE)

---

**Criado e mantido por [*Miguel R B Reis*](https://miguelreis.is-a.dev)**

*Gerador FPO — Projeto independente de automação para facilitar a preparação de arquivos de importação no sistema FPO do SIA/SUS.*

Leia a [Documentação](docs/ManualOperacionalSIASUS2016.pdf) oficial do [SIA/SUS](https://sia.datasus.gov.br/principal/index.php)

Conheça um pouco mais sobre o desenvolvimento desse [projeto](https://miguelreis.is-a.dev/?projeto=geradorfpo)

<div align="center">
     <img src="web/assets/logoFPOAnimado.svg" width="200" height="auto">
</div>