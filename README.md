
# P1 — Análise de viabilidade para um caso real

Análise técnica de viabilidade do uso de inteligência artificial (LLMs) no atendimento a estudantes de uma instituição de ensino digital.

## Resumo do caso

A instituição recebe milhares de mensagens mensais de estudantes sobre matrícula, documentos, pagamentos, calendário acadêmico, revisão de notas, acesso ao ambiente virtual e solicitações administrativas.Atualmente, a equipe lê, classifica, encaminha e, em alguns casos, redige uma resposta inicial.

A direção considera usar IA para:

- Classificar mensagens por assunto;
- Identificar prioridade;
- Encaminhar ao setor responsável;
- Produzir rascunhos de resposta;
- Enviar automaticamente respostas simples;
- Apoiar decisões de revisão de nota, benefício financeiro ou medidas acadêmicas.

Antes de qualquer desenvolvimento, foi solicitada uma análise técnica independente.

**Pergunta motriz:** esse problema deveria realmente ser resolvido com inteligência artificial?

## Objetivo do projeto

Produzir uma recomendação técnica fundamentada sobre **onde**, **como** e **sob quais condições** a IA deve ou não deve ser utilizada.

A recomendação pode ser favorável, parcial ou desfavorável, podendo variar de acordo com cada funcionalidade analisada.

## Níveis do projeto

O projeto é incremental e está dividido em três níveis:

| Nível | Tag | Foco principal |
|---|---|---|
| Básico | `p1-basico` | Compreensão do problema, decomposição e análise inicial |
| Intermediário | `p1-intermediario` | Testes de prompts e critérios de qualidade |
| Avançado | `p1-avancado` | Riscos, governança e recomendação final consolidada |

## Estrutura dos arquivos

```text
p1-viabilidade-ia/
├── README.md
├── MEMORANDO_TECNICO.md
├── LICENSE
├── prompts/
│   ├── prompt_classificacao_v1.md
│   ├── prompt_classificacao_v2.md
│   └── prompt_classificacao_v3.md
├── testes/
│   ├── testes_classificacao.md
│   ├── testes_intermediario.md
│   ├── casos_intermediario.json
│   └── respostas_intermediario.md
├── rodar_prompt.py
├── rodar_testes.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Ferramentas utilizadas

- **Modelo de linguagem:** Google Gemini (via API `google-genai`).
- **Linguagem de programação:** Python 3.
- **Bibliotecas:** `google-genai` e `python-dotenv`.
- **Ambiente de testes:** mensagens 100% fictícias, sem utilização de dados reais de estudantes.

## Como reproduzir os testes

### 1. Clonar o repositório

Clone o repositório e acesse a pasta do projeto:

```bash
git clone URL_DO_REPOSITORIO
cd p1-viabilidade-ia
```

### 2. Criar um ambiente virtual

Crie o ambiente virtual com o comando:

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Ative o ambiente virtual conforme seu sistema operacional:

**Windows (CMD):**

```bash
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

Após a ativação, aparecerá `(.venv)` no início da linha do terminal, indicando que o ambiente virtual está ativo.

### 4. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e configure sua chave da API:

```ini
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.5-flash-lite
```

Você pode utilizar outro modelo Gemini disponível, conforme a compatibilidade da API.

### 6. Executar o script

Com o ambiente virtual ativado e as variáveis configuradas, execute:

```bash
python rodar_prompt.py
```

### 7. Realizar o teste

Digite uma mensagem fictícia quando solicitado.

O script carrega o prompt localizado em:

```text
prompts/prompt_classificacao_v1.md
```

Em seguida, substitui o marcador da mensagem pelo conteúdo digitado, envia a solicitação ao modelo Gemini e exibe a resposta gerada.

### 8. Testes do Nível Intermediário

Com o ambiente virtual ativado e o `.env` preenchido, execute na pasta principal do projeto:

```
python rodar_testes.py
```

O script roda os 9 casos fictícios de `testes/casos_intermediario.json` nas três versões do prompt (v1, v2 e v3) e salva as respostas em `testes/respostas_<data>_<hora>.md`. O caso 10 não usa IA e está descrito em [testes_intermediario.md](testes/testes_intermediario.md), junto com os critérios e os resultados.

### Arquivos dos testes

- `testes/casos_intermediario.json`: contém as 9 mensagens fictícias e o resultado esperado de cada uma. O script lê esse arquivo para testar as três versões do prompt com as mesmas mensagens.
- `testes/respostas_<data>_<hora>.md`: gerado pelo script, guarda as respostas do modelo para cada caso e versão. Foi usado para avaliar e comparar os prompts e serve como evidência dos resultados.

# Memorando técnico

O documento [MEMORANDO_TECNICO.md](MEMORANDO_TECNICO.md) apresenta a análise das funcionalidades, os prompts protótipos, os critérios e resultados dos testes, os riscos e as recomendações sobre o uso de IA.

# Vídeo de apresentação

[Avaliação de uma Proposta de Uso de IA para uma Instituição de Ensino, TrendsIA P1 - Roberta Bezerra](https://youtu.be/VpDpfHHWxVo)

# Identificação do autor

Projeto desenvolvido para o programa de capacitação **Trends IA**, por _Roberta Bezerra_.
