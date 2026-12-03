<div align="center">
<img src="web/assets/logoGeradorFPOAnimado.svg" alt="Logo Gerador FPO - SIA/SUS" width="800" height="auto">
<img src="web/assets/previewGeradorFPO.webp">
</div>

<h1 align="center">Gerador FPO - SIA / SUS</h1>

*Digitação manual das Fichas de Programação Orçamentária para cada estabelecimento individualmente?*
**Nunca mais!**

**Ferramenta independente para automação da formatação de arquivos de importação da Ficha de Programação Orçamentária (FPO), a partir de relatórios de produção ambulatorial BPAI e BPAC.**

*Sem login. Sem cadastros. Use sempre que precisar.*

O Gerador FPO automatiza a organização e a formatação das informações de produção ambulatorial, facilitando a preparação dos arquivos utilizados no processo de importação para o sistema FPO.

## SUMÁRIO

1. [Acesso rápido](#1-acesso-rápido)
2. [Funcionalidades](#2-funcionalidades)
3. [Como utilizar](#3-como-utilizar)
     1. [Versão web](#31-versão-web)
     2. [Executável windows](#32-download-e-instalação-windows)
     3. [Executável linux](#33-download-e-instalação-linux)
4. [O que ele faz? E como?](#4-mas-o-que-ele-faz-e-como)
5. [Processamento e privacidade](#5-processamento-e-privacidade)
6. [Fator de ajuste](#6-finalidade-do-fator-de-ajuste)
7. [Responsabilidade e vínculo](#7-aviso-de-responsabilidade-e-isenção-de-vínculo-oficial)
8. [Tecnologias utilizadas](#8-tecnologias-utilizadas)
9. [Contribuindo](#9-contribuindo)
10. [Licença](#10-licença)

## 1. Acesso rápido

| Recurso | Acesso |
|---|---|
| **Gerador FPO Web** | [Acessar a ferramenta diretamente pelo navegador](https://miguelreisb.github.io/Gerador-FPO-SIASUS/) |
| **Gerador FPO Windows / Linux** | [Baixar executável do programa](https://github.com/MiguelReisB/Gerador-FPO-SIASUS/releases) |
| **Tutorial de utilização** | [Consultar intruções de uso](https://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/instructions.html) |
| **Política de Privacidade** | [Consultar a política de privacidade](https://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/privacy-policy.html) |

## 2. Funcionalidades

- Processamento de relatórios BPA Individualizado (BPAI).
- Processamento de relatórios BPA Consolidado (BPAC).
- Agrupamento e consolidação das quantidades por CNES e procedimento.
- Geração de arquivo no formato utilizado para importação na FPO.
- Configuração da competência no formato AAAAMM.
- Aplicação de fator de ajuste percentual sobre as quantidades processadas.
- Download do arquivo FPO gerado.
- Processamento local por meio do navegador, utilizando Python com Pyodide.

## 3. Como utilizar

### 3.1 Versão Web

1. Acesse o [Gerador FPO](http://miguelreisb.github.io/Gerador-FPO-SIASUS/).
2. Selecione pelo menos um relatório de origem (BPAI ou BPAC).
3. Informe a competência desejada no formato AAAAMM.
4. Selecione o fator de ajuste percentual.
5. Clique em **Gerar arquivo FPO**.
6. Após a conclusão do processamento, faça o download do arquivo gerado.
7. Confira o resultado e realize os procedimentos de validação e importação no sistema FPO.

Para instruções detalhadas, consulte o [Tutorial de Utilização](http://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/instructions.html).

---

### 3.2 Download e instalação (Windows)

O Gerador FPO possui uma versão executável para Windows (`.exe`), permitindo utilizar a ferramenta sem precisar instalar Python ou configurar um ambiente de desenvolvimento, executando com apenas dos cliques sobre a aplicação.

#### Como baixar

1. Acesse a página de [Releases do Gerador FPO](https://github.com/MiguelReisB/Gerador-FPO-SIASUS/releases).
2. Localize a versão mais recente disponibilizada.
3. Na seção **Assets**, procure pelo arquivo `GeradorFPOWindows.exe`.
4. Clique no arquivo para iniciar o download.
5. Aguarde a conclusão e localize o executável na pasta de de destino do download do computador.

#### Como executar

1. Localize o arquivo `GeradorFPOWindows.exe`.
2. Dê dois cliques sobre ele para iniciar o programa.
     1. Caso o Windows exiba um aviso de segurança, verifique se o arquivo foi baixado da página oficial de Releases do projeto antes de decidir se deseja executá-lo.
4. Após a abertura, utilize a interface para selecionar os relatórios BPAI ou BPAC, informar a competência e configurar o fator de ajuste.
5. Gere e salve o arquivo FPO conforme as instruções apresentadas na ferramenta.

---

### 3.3 Download e instalação (Linux)

O Gerador FPO também possui uma versão executável para distribuições Linux, atendendo aos mais variados casos e possíveis situações dos gestores / funcionários da saúde.

#### Como baixar

1. Acesse a página de [Releases do Gerador FPO](https://github.com/MiguelReisB/Gerador-FPO-SIASUS/releases).
2. Localize a versão mais recente disponibilizada.
3. Na seção **Assets**, procure pelo arquivo `GeradorFPOLinux.exe`.
4. Clique no arquivo para iniciar o download.
5. Aguarde a conclusão e localize o executável na pasta de de destino do download do computador.

#### Como executar

1. Localize o arquivo `GeradorFPOWindows.exe`.
2. Dê dois cliques sobre ele para iniciar o programa.
     1. Caso ocorra um erro ao tentar abri-lo com dois cliques diretamente pelo ícone, na área de trabalho por exemplo, localize o programa pelo navegador de arquivos do sistema e clique duas vezes em cima dele. Se preferir, clique com botão direito sobre o ícone do programa na área de trabalho, clique em `properties` (propriedades) e ative a opção `Executable as Program` (Executável como programa);
     2. Em seguida, feche a janela de propriedades e clique novamente sobre o ícone com botão direito e depois em "Run as a program" (Executar como programa);
4. Após a abertura, utilize a interface para selecionar os relatórios BPAI ou BPAC, informar a competência e configurar o fator de ajuste.
5. Gere e salve o arquivo FPO conforme as instruções apresentadas na ferramenta.

**Tudo local. Tudo seguro**

---

## 4. Mas o que ele faz? E como?

### O motor que move a lógica:

Os sistemas federais responsáveis pela síntese da produção ambulatorial dos estabelecimentos de saúde, como o caso do SIA/SUS, baseiam-se em arquivos de texto ASCII para leitura e importação, e estes arquivos possuem strings (cadeias / sequências) de caracteres sem delimitadores entre os campos, onde cada campo ocupa determinado intervalo de posições definido por seu layout oficial (FPO é um layout, BPA é outro, APAC, SIA...) e, cada sistema lê o conteúdo desse arquivo exclusivamente pela posição inicial (Ini) e final (Fim), tamanho (Tam) - Este é fixo, que não varia conforme o dado - e formato de preenchimento (CHAR para letras do alfabeto alinhadas à esquerda preenchidas com espaço em branco à direita; NUM para dígitos alinhadas à direita e preenchidas com zeros à esquerda).

*E foi pensado e estudado sobre essa informação que o Gerador FPO foi construído, veja bem:*

A estrutura padrão e posicionamento das informações exportadas dos relatórios retirados do BPA que a aplicação foi feita pra ler são as seguintes:

BPAI-REL:
```
CNES: 1111111

SQ CNS/CPF PACIENTE/NOME  DT.NASC SEXO RACA MUNIC. DT.ATEND.  PROCEDIMENTO   QTD. CID. CA. SITUACAO
01 11122233344    01/01/2000 M    01  310000 19/10/2026 XX.XX.XX.XXX-X     1 Z000 01  Sem Erros
       NOME DO(A) PACIENTE 
```

BPAC-REL:
```
CNES: 2222222

COMPET  FOLHA SEQ PROCEDIMENTO   CBO    IDADE    QTDE SITUACAO
10/2026 001    01 03.01.01.007-2 225112   0XX       1 Sem Erros
```

**Feio, não?**

Porém, se pararmos pra analisar essa estrutura, percebemos que ela é construída e estruturada em colunas, separadas por espaço. 

Colocando isso em uma tabela...

BPAI-REL

CNES: 1111111

| SQ | CNS/CPF | PACIENTE/NOME | DT.NASC | SEXO | RACA | MUNIC.| DT.ATEND. | PROCEDIMENTO | QTD. | CID | CA. | SITUACAO |
|----|---------|---------------|---------|------|------|-------|-----------|--------------|------|-----|-----|------|
| 01 | 11122233344 | NOME DO(A) PACIENTE | 01/01/2000 | M | 01 | 310000 | 19/10/2026 | 99.99.99.999-9 | 1 |Z000 | 01 | Sem erros |


BPAC-REL

CNES: 2222222

| COMPET | FOLHA | SEQ | PROCEDIMENTO | CBO | IDADE | QTDE. | SITUACAO |
|--------|-------|-----|--------------|-----|-------|-------|----------|
| 10/2026 | 001 | 01 | 99.99.99.999-9 |225112| 0XX  | 4    | Sem erros |


Analisar dessa maneira fica mais amigável e entendível, principalmente para um programa identificar onde fica cada informação, você não acha?

Logo em seguida, se estudarmos o layout de importação do FPO e entendermos que a leitura de arquivos para importação se dá por: *1 registro na FPO = 1 linha no arquivo*, notamos que as informações estritamente necessárias encontradas nos relatórios do BPA para montar esta linha são:

1. Competência (ocupando o espaço dos primeiros 6 caracteres na linha);
2. CNES (ocupando os próximos 7 caracteres);
3. Procedimento (ocupando os próximos 9 caracteres - sem registrar o útlimo dígito verificador, aquele que fica após o hífen);
4. Quantidade (ocupando 8 caracteres e preenchidas com zeros à esquerda, da posição 25 a 32)

**E só**

- Não precisa de nome do paciente;
- Não precisa de sua idade;
- Não precisa do seu CPF ou CNS;
- Não é necessário saber o CBO do profissional responsável por aquele procedimento.

*Dados sensiveis e dados pessoais quase que nulos*

### A lógica que move a automação:

Portanto, criando um simples script em Python para, em ordem:

1. Ler os relatórios informados;
2. Identificar se o relatório está no formato correto (se é um relatório do BPA individualizado e/ou do BPA consolidado);
3. Extrair as informações necessárias com base em suas determinadas posições no relatório;
4. Realizar a soma da quantidade realizada de cada procedimento em cada CNES sempre que ele aparece, sem repetir o procedimento nem o CNES (ou seja, ele aparece uma vez com a quantidade 1 no CNES xxxxxxx, em seguida outra vez com a quantidade 2 no mesmo CNES, o programa não cria duas linhas separadas com o mesmo procedimento, e sim uma linha com a quantidade 3 para aquele CNES) utilizando um `dict` (dicionário);
5. Concatenar as informações extraídas em uma String para cada registro;
6. E adicionar informações extras que são constantes em cada registro, com uma quebra de linha sempre que terminado...

Teremos algo assim: 

```
20261011111119999999992400000001000000000000000000000000000000
20261022222229999999992400000004000000000000000000000000000000
```

Assim que terminado de passar por todo o(s) relatório(s) informado(s), o programa gera o arquivo com a formatação aceita pelo FPO, disponibiliza esse arquivo para download, fornece um resumo do que foi gerado...

E pronto.

## 5. Processamento e privacidade

O processamento dos relatórios (no módulo web) é realizado localmente no navegador  do usuário, por meio do ambiente Python disponibilizado pelo [Pyodide](https://github.com/pyodide/pyodide).

Os arquivos selecionados são utilizados pelo próprio navegador durante a execução da ferramenta, sem necessidade de envio do conteúdo dos relatórios para um servidor externo.

Para mais informações, consulte a [Política de Privacidade](http://miguelreisb.github.io/Gerador-FPO-SIASUS/pages/privacy-policy.html).

## 6. Finalidade do fator de ajuste

O Gerador FPO disponibiliza a possibilidade de aplicar um percentual de ajuste aos quantitativos consolidados dos relatórios BPAI e BPAC.

Esse recurso permite simular diferentes cenários de planejamento a partir dos dados históricos de produção, auxiliando a análise e a elaboração de propostas de programação físico-orçamentária.

O percentual aplicado não representa uma recomendação automática de programação, tampouco substitui a avaliação técnica e a aprovação dos responsáveis pela gestão.

## 7. Aviso de responsabilidade e isenção de vínculo oficial

Este projeto é uma ferramenta independente, de caráter estritamente técnico e operacional, e não possui vínculo institucional, parceria, aprovação ou homologação pelo Ministério da Saúde ou pelo DATASUS.

Sua finalidade limita-se à automação da leitura, consolidação e formatação de dados para geração de arquivos no layout de importação da Ficha de Programação Orçamentária (FPO).

O sistema não realiza validação orçamentária, análise de contratos, avaliação da capacidade instalada dos estabelecimentos ou aprovação da programação físico-orçamentária.

A utilização dos dados de produção como referência para planejamento não substitui a análise técnica necessária à definição das metas. Os quantitativos programados devem ser avaliados conforme a capacidade operacional do estabelecimento, os contratos ou convênios vigentes, a programação pactuada e os recursos financeiros disponíveis.

A conferência dos valores, a validação da programação e a obtenção da aprovação junto ao gestor municipal ou estadual competente são de responsabilidade dos usuários e dos respectivos responsáveis pela gestão.

Após a importação, o usuário deve obrigatoriamente conferir os resultados e os relatórios de crítica emitidos pelo sistema oficial, verificando possíveis inconsistências antes de considerar a programação concluída.

**O arquivo gerado pelo projeto não representa uma programação aprovada nem garante sua aceitação pelo sistema oficial.**

**Nota:** *A aplicação não aplica valores incrementais aos procedimentos, tarefa delegada exclusivamente ao próprio sistema federal FPO conforme cadastro prévio e habilitação do estabelecimento de saúde.*


## 8. Tecnologias utilizadas

- **Python:** processamento e geração dos arquivos.
- **Pyodide:** execução do Python diretamente no navegador.
- **JavaScript:** integração entre a interface e o ambiente Python.
- **HTML5 e CSS3:** estrutura e apresentação da interface.
- **GitHub Pages:** hospedagem da versão web.

## 9. Contribuindo
*Encontrou um bug ou tem algo que gostaria de ser implementado / ver na aplicação?*
- Sinta-se à vontade para abrir uma [issue / tarefa](https://github.com/MiguelReisB/Gerador-FPO-SIASUS/issues), descrevendo a funcionalidade ou bug encontrado;
- Se possuir uma conta no [GitHub](https://github.com/signup) e [Git](https://git-scm.com/) instalado na máquina, você tem total liberdade para:
  - "Garfar" (dar um ['fork'](https://github.com/MiguelReisB/Gerador-FPO-SIASUS/fork)) do repositório;
  - Clonar o repositório que você "Garfou" pelo terminal do PC com `git clone https://github.com/seu-usuario/Gerador-FPO-SIASUS.git`, e então `cd Gerador-FPO-SIASUS`;
  - Ligar o repositório clonado na sua máquina ao seu repositório garfado nesse mesmo terminal com `git remote add origin https://github.com/seu-usuario/Gerador-FPO-SIASUS.git`;
  - Implementar sua nova funcionalidade / correção na sua própria máquina;
  - Fazer o fluxo `git add *`, `git commit -m "Sua mensagem de commit aqui"`, `git push origin main`;
  - E no repositório garfado no GitHub, clicar em "Contribuir / Contribute" e criar uma Pull Request com sua nova implementação / correção.
- Se não possuir nem tiver interesse em criar uma conta no GitHub nem Git instalado na sua máquina, uma outra opção e forma de ajudar a melhorar esse projeto é enviando um [e-mail](mailto:miguelriboreis@gmail.com) ou [mensagem pelo WhatsApp](https://wa.me/5537999343449) diretamente para mim, descrevendo sua ideia, sugestão, o que for.

A análise do que foi alterado será feita o mais rápido possível.

Toda e qualquer ajuda / sugestão / crítica é mais do que bem-vinda!

## 10. Licença
MIT | [Ver licença](LICENSE)

---

**Criado e mantido por [*Miguel R B Reis*](https://miguelreis.is-a.dev)**

*Gerador FPO — Projeto independente de automação para facilitar a preparação de arquivos de importação no sistema FPO do SIA/SUS.*

Leia a [Documentação](docs/ManualOperacionalSIASUS2016.pdf) oficial do [SIA/SUS](https://sia.datasus.gov.br/principal/index.php)

Conheça um pouco mais sobre o desenvolvimento desse [projeto](https://miguelreis.is-a.dev/?projeto=geradorfpo)

<div align="center">
     <img src="web/assets/logoFPOAnimadoWhiteBG.svg" width="200" height="auto">
</div>
