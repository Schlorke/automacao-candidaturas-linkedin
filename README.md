# 🤖 Sistema de Automação de Candidaturas LinkedIn

Sistema inteligente para análise e automação de candidaturas em vagas remotas no LinkedIn, focado em posições de Desenvolvedor Full Stack.

---

## 📋 ÍNDICE

- [Sobre o Projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Tecnologias](#tecnologias)
- [Instalação](#instalação)
- [Como Usar](#como-usar)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Algoritmo de Match Score](#algoritmo-de-match-score)
- [Documentação Adicional](#documentação-adicional)
- [Limitações](#limitações)
- [Contribuindo](#contribuindo)

---

## 🎯 SOBRE O PROJETO

Este sistema foi desenvolvido para **automatizar e otimizar o processo de candidatura** em vagas remotas no LinkedIn, especificamente para desenvolvedores Full Stack que utilizam tecnologias como React, Next.js, TypeScript e Node.js.

### **Objetivos Principais**

- ✅ **Automatizar análise** de vagas remotas
- ✅ **Calcular match score** baseado em tecnologias e requisitos
- ✅ **Priorizar vagas** com maior probabilidade de sucesso
- ✅ **Facilitar candidaturas** em massa de forma inteligente
- ✅ **Gerar relatórios** detalhados das candidaturas

### **Para Quem é Este Sistema?**

- Desenvolvedores Full Stack buscando oportunidades remotas
- Profissionais que querem otimizar tempo na busca de emprego
- Candidatos que desejam focar em vagas com alto match de compatibilidade

---

## ⚡ FUNCIONALIDADES

### **1. Análise Inteligente de Vagas**

- Extração automática de informações de vagas
- Cálculo de match score baseado em tecnologias
- Identificação de vagas com candidatura simplificada
- Verificação de número de candidatos
- Filtro por data de publicação

### **2. Sistema de Match Score**

- Algoritmo que analisa compatibilidade entre perfil e vaga
- Pontuação baseada em tecnologias (React, Next.js, TypeScript, etc.)
- Penalidades para tecnologias não compatíveis
- Bônus para vagas remotas

### **3. Automação com Selenium + Visão Computacional** ⭐ NOVO

- Navegação automática no LinkedIn
- Extração de dados de vagas
- Candidatura automática (quando possível)
- **Fallback inteligente com visão computacional** quando Selenium falha
- **Preenchimento automático de formulários** usando dados do currículo
- Logs detalhados de todas as ações

### **4. Geração de Relatórios**

- Relatórios em texto formatado
- Logs estruturados em JSON
- Estatísticas de match score
- Lista de vagas priorizadas

### **5. Priorização Inteligente**

- Ordenação por match score
- Priorização de vagas recentes (<24h)
- Foco em vagas com poucos candidatos
- Preferência por candidatura simplificada

---

## 🛠️ TECNOLOGIAS

### **Linguagem**

- **Python 3.8+**

### **Bibliotecas Principais**

- **Selenium**: Automação de navegador web
- **webdriver-manager**: Gerenciamento automático de drivers
- **PyPDF2** (opcional): Extração de dados do currículo PDF
- **dataclasses**: Estruturas de dados tipadas
- **json**: Serialização de dados
- **datetime**: Manipulação de datas
- **Browser Tools MCP**: Visão computacional e interação visual (via IA)

### **Ferramentas**

- **Chrome WebDriver**: Navegador automatizado
- **LinkedIn Jobs**: Plataforma de vagas (via scraping)

---

## 📦 INSTALAÇÃO

### **Pré-requisitos**

1. **Python 3.8 ou superior**

   ```bash
   python --version
   ```

2. **Google Chrome** instalado

3. **Conta LinkedIn** ativa

### **Passo a Passo**

1. **Clone o repositório** (ou baixe os arquivos)

   ```bash
   git clone <url-do-repositorio>
   cd Vagas
   ```

2. **Crie um ambiente virtual** (recomendado)

   ```bash
   # Windows:
   py -m venv venv
   venv\Scripts\activate

   # Linux/Mac:
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências**

   ```bash
   # Dependências principais
   py -m pip install -r requirements.txt

   # Ou para desenvolvimento (inclui ferramentas de lint/format)
   py -m pip install -r requirements-dev.txt

   # Ou use o script de tarefas:
   py tasks.py install-dev
   ```

4. **Verifique a instalação**
   ```bash
   py -c "import selenium; print('Selenium instalado!')"
   ```

---

## 🚀 COMO USAR

### **Opção 1: Análise de Vagas (Sem Candidatura)**

Execute apenas a análise de vagas disponíveis:

```bash
python executar_automacao_remotas.py
```

**O que acontece:**

- Analisa vagas remotas disponíveis
- Calcula match scores
- Gera relatório em `relatorio_vagas_remotas.txt`
- Salva log em `log_candidaturas.json`
- **NÃO faz candidaturas**

### **Opção 2: Automação Completa (Com Candidatura)**

Execute a automação completa com candidaturas:

```bash
python automacao_candidaturas_otimizada.py
```

**O que acontece:**

1. Abre navegador Chrome
2. **Você precisa estar logado no LinkedIn**
3. Busca vagas remotas
4. Analisa e filtra (match ≥70%)
5. Candidata automaticamente
6. Gera logs e relatórios

**⚠️ IMPORTANTE:**

- Faça login no LinkedIn antes de executar
- O navegador ficará aberto para você acompanhar
- Algumas candidaturas podem precisar confirmação manual

### **Opção 3: Automação com Visão Computacional** ⭐ NOVO

Execute a automação com fallback inteligente de visão computacional:

```bash
python automacao_com_visao_computacional.py
```

**O que acontece:**

1. Abre navegador Chrome
2. **Você precisa estar logado no LinkedIn**
3. Busca vagas remotas
4. Tenta candidatar usando Selenium
5. **Quando Selenium falha, a IA assume controle visualmente**
6. IA usa browser tools para clicar em botões e preencher formulários
7. Gera logs e relatórios

**🎯 Vantagens:**

- ✅ **Mais robusto**: Funciona mesmo quando Selenium falha
- ✅ **Preenchimento automático**: Usa dados do seu currículo PDF
- ✅ **Intervenção inteligente**: IA identifica elementos visualmente
- ✅ **Sem interrupção**: Processo continua automaticamente após intervenção

**📚 Documentação:**

- Veja `GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md` para detalhes completos
- Veja `exemplo_intervencao_ia.py` para exemplos de código

### **Opção 3: Candidatura em Vagas Específicas**

Para candidatar em vagas pré-configuradas:

1. Edite `automacao_selenium_linkedin.py`
2. Adicione URLs das vagas desejadas
3. Execute:
   ```bash
   python automacao_selenium_linkedin.py
   ```

---

## 📁 ESTRUTURA DO PROJETO

```
Vagas/
├── agents.md                    # Contexto completo para agentes de IA
├── README.md                    # Este arquivo (documentação principal)
│
├── src/                         # Código fonte
│   ├── automacao_candidaturas_otimizada.py
│   ├── automacao_com_visao_computacional.py  # ⭐ Principal com fallback visual
│   ├── automacao_candidaturas.py
│   ├── automacao_selenium_linkedin.py
│   ├── executar_automacao_remotas.py
│   ├── assistente_visual_ia.py
│   └── exemplo_intervencao_ia.py
│
├── docs/                        # Documentação organizada
│   ├── guides/                 # Guias práticos
│   │   ├── GUIA_EXECUCAO_AUTOMACAO.md
│   │   ├── GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md
│   │   ├── CHECKLIST_CANDIDATURAS.md
│   │   ├── EXPLICACAO_WARNINGS.md
│   │   ├── LIMITACAO_AUTOMACAO.md
│   │   └── SOLUCAO_FINAL.md
│   ├── strategies/             # Estratégias e templates
│   │   ├── ESTRATEGIA_CANDIDATURA_LINKEDIN.md
│   │   ├── TEMPLATES_MENSAGENS.md
│   │   ├── ACOES_IMEDIATAS.md
│   │   └── ACAO_IMEDIATA_AGORA.md
│   ├── references/             # Referências técnicas
│   │   ├── AUTOMACAO_VAGAS_REMOTAS.md
│   │   ├── README_AUTOMACAO.md
│   │   ├── RESUMO_EXECUTIVO.md
│   │   ├── RESUMO_INTEGRACAO_VISAO_COMPUTACIONAL.md
│   │   ├── VAGAS_ATUALIZADAS_ANALISE.md
│   │   └── VAGAS_OTIMIZADAS_FINAL.md
│   ├── templates/              # Templates reutilizáveis
│   └── README.md               # Índice da documentação
│
├── data/                       # Logs e relatórios gerados
│   ├── log_candidaturas.json
│   └── relatorio_vagas_remotas.txt
│
└── assets/                     # Arquivos estáticos
    └── harry-schlorke-curriculo.pdf
```

---

## 🧮 ALGORITMO DE MATCH SCORE

O sistema utiliza um algoritmo de pontuação para calcular a compatibilidade entre o perfil do candidato e cada vaga.

### **Fórmula Base**

```
Score Final = Base (50) + Tecnologias Positivas - Penalidades + Bônus
Score Final = min(100, max(0, Score Final))
```

### **Tecnologias que Aumentam Score**

| Tecnologia | Pontos      |
| ---------- | ----------- |
| React      | +25         |
| Next.js    | +25         |
| TypeScript | +20         |
| Node.js    | +20         |
| PostgreSQL | +15         |
| Prisma     | +15         |
| Full Stack | +20         |
| Remoto     | +10 (bônus) |

### **Penalidades**

| Item                  | Pontos |
| --------------------- | ------ |
| Senior/Sênior         | -25    |
| .NET (sem React)      | -20    |
| Java (sem JavaScript) | -15    |
| Ruby/Rails            | -20    |
| JDE                   | -30    |

### **Exemplo de Cálculo**

**Vaga:** "Desenvolvedor Full Stack React + Node.js (Remoto)"

```
Base: 50
+ React: +25
+ Full Stack: +20
+ Node.js: +20
+ Remoto: +10
= 125 → Limitado a 100
```

**Score Final: 100%** ✅

---

## 📚 DOCUMENTAÇÃO ADICIONAL

### **Documentação Principal**

- **[agents.md](agents.md)**: ⭐ **Contexto completo para agentes de IA** - **SEMPRE consulte este arquivo primeiro!**
- **[docs/README.md](docs/README.md)**: Índice completo da documentação organizada

### **Guias Práticos**

- **[docs/guides/GUIA_EXECUCAO_AUTOMACAO.md](docs/guides/GUIA_EXECUCAO_AUTOMACAO.md)**: Guia passo a passo de execução
- **[docs/guides/CHECKLIST_CANDIDATURAS.md](docs/guides/CHECKLIST_CANDIDATURAS.md)**: Checklist completo de candidaturas

### **Estratégias**

- **[docs/strategies/ESTRATEGIA_CANDIDATURA_LINKEDIN.md](docs/strategies/ESTRATEGIA_CANDIDATURA_LINKEDIN.md)**: Estratégia completa de candidatura
- **[docs/strategies/TEMPLATES_MENSAGENS.md](docs/strategies/TEMPLATES_MENSAGENS.md)**: Templates de mensagens para recrutadores

### **Documentação Técnica**

- **[docs/references/AUTOMACAO_VAGAS_REMOTAS.md](docs/references/AUTOMACAO_VAGAS_REMOTAS.md)**: Detalhes técnicos da automação
- **[docs/references/COMO_CURSOR_USA_CONTEXTO.md](docs/references/COMO_CURSOR_USA_CONTEXTO.md)**: Como garantir que o Cursor use `agents.md` como contexto

---

## ⚠️ LIMITAÇÕES

### **Limitações Técnicas**

1. **Proteção do LinkedIn**
   - Botões de candidatura podem estar protegidos
   - JavaScript dinâmico pode dificultar automação
   - Possível detecção de automação

2. **Autenticação**
   - Requer login manual no LinkedIn
   - Sessões podem expirar
   - CAPTCHAs podem aparecer

3. **Rate Limiting**
   - LinkedIn pode limitar ações automatizadas
   - Necessário pausas entre candidaturas
   - Risco de bloqueio temporário

### **Soluções Implementadas**

- ✅ Modo manual quando automação falha
- ✅ Logs detalhados para debug
- ✅ Pausas inteligentes entre ações
- ✅ Sistema continua mesmo se uma vaga falhar

---

## 🎯 CASOS DE USO

### **Caso 1: Análise Inicial**

Você quer apenas ver quais vagas têm bom match, sem candidatar:

```bash
python executar_automacao_remotas.py
```

### **Caso 2: Candidatura Automática**

Você quer candidatar automaticamente nas melhores vagas:

```bash
python automacao_candidaturas_otimizada.py
```

### **Caso 3: Vagas Específicas**

Você já identificou vagas específicas e quer candidatar:

1. Edite `automacao_selenium_linkedin.py`
2. Adicione URLs das vagas
3. Execute o script

---

## 📊 RESULTADOS ESPERADOS

### **Após Execução**

Você terá:

- ✅ Relatório em texto (`data/relatorio_vagas_remotas.txt`)
- ✅ Log estruturado em JSON (`data/log_candidaturas.json`)
- ✅ Lista de vagas priorizadas
- ✅ Estatísticas de match score
- ✅ Candidaturas realizadas (se executou automação)

### **Métricas Típicas**

- **Vagas analisadas**: 7-20 vagas
- **Vagas com match ≥70%**: 4-8 vagas
- **Match médio**: 60-75%
- **Taxa de candidatura**: 50-70% das vagas com match alto

---

## 🔐 SEGURANÇA E PRIVACIDADE

### **Considerações Importantes**

- ⚠️ **Dados pessoais**: Sistema não armazena credenciais
- ⚠️ **Sessões**: Requer login manual (não automatiza login)
- ⚠️ **Logs**: Contêm apenas informações públicas de vagas
- ⚠️ **Termos de uso**: Você é responsável por cumprir ToS do LinkedIn

### **Recomendações**

- Use o sistema de forma responsável
- Respeite os limites do LinkedIn
- Não abuse da automação
- Revise candidaturas antes de submeter (quando possível)

---

## 🚀 MELHORIAS FUTURAS

### **Funcionalidades Planejadas**

- [x] **Visão Computacional como Fallback** ✅ Implementado
- [ ] Machine Learning para prever taxa de sucesso
- [ ] Integração com LinkedIn API oficial
- [ ] Dashboard web para acompanhamento
- [ ] Sistema de notificações
- [ ] Suporte para outras plataformas (Indeed, Glassdoor)

---

## 🤝 CONTRIBUINDO

Este é um projeto pessoal, mas sugestões são bem-vindas!

### **Como Contribuir**

1. Identifique melhorias ou bugs
2. Documente suas sugestões
3. Teste antes de sugerir mudanças
4. Seja respeitoso e construtivo

---

## 📞 SUPORTE

### **Problemas Comuns**

**Erro: "ChromeDriver not found"**

- Solução: O webdriver-manager deve instalar automaticamente. Verifique se o Chrome está instalado.

**Erro: "Element not found"**

- Solução: O LinkedIn pode ter mudado a estrutura. Atualize os seletores no código.

**Candidaturas não funcionam**

- Solução: Algumas vagas requerem interação manual. Use o modo manual quando necessário.

### **Documentação de Ajuda**

- **Guias**: Veja `docs/guides/` para guias práticos
- **Estratégias**: Consulte `docs/strategies/` para estratégias de candidatura
- **Referências**: Leia `docs/references/` para documentação técnica
- **Índice completo**: Veja `docs/README.md` para navegação

---

## 🔧 DESENVOLVIMENTO

### Comandos de Desenvolvimento

O projeto usa `tasks.py` para comandos de desenvolvimento (padrão Python):

```bash
# Instalação
py tasks.py install        # Instala dependências principais
py tasks.py install-dev    # Instala dependências de desenvolvimento

# Linting e Formatação
py tasks.py lint           # Verifica erros de linting
py tasks.py lint-fix       # Corrige erros automaticamente
py tasks.py format         # Formata código Python
py tasks.py format-check   # Verifica formatação sem alterar
py tasks.py check-all      # Verifica tudo (lint + format)

# Formatação Markdown (opcional - requer pnpm)
py tasks.py format-md      # Formata arquivos Markdown
py tasks.py format-all     # Formata tudo (Python + Markdown)
```

**Nota:** No Windows, use `py` (launcher Python). No Linux/Mac, use `python3` ou `python`.

### Estrutura de Arquivos

```
.
├── src/                    # Código fonte
├── docs/                   # Documentação
├── data/                   # Dados gerados
├── assets/                 # Arquivos estáticos
├── requirements.txt        # Dependências principais
├── requirements-dev.txt    # Dependências de desenvolvimento
├── pyproject.toml         # Configuração do projeto (Ruff, Black)
├── setup.py               # Script de instalação
├── tasks.py               # Scripts de desenvolvimento
└── README.md              # Este arquivo
```

### Ferramentas de Qualidade

- **Ruff**: Linter rápido e moderno
- **Black**: Formatador de código (linha máxima: 100 caracteres)
- **Prettier**: Formatador Markdown (opcional, via pnpm)

### Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para mais detalhes sobre como contribuir.

---

## 📝 LICENÇA

Este projeto é de uso pessoal. Use por sua conta e risco.

---

## 🎓 CONTEXTO DO PROJETO

Este sistema foi desenvolvido para otimizar o processo de busca de emprego para um desenvolvedor Full Stack que:

- Trabalha com React, Next.js, TypeScript, Node.js
- Busca oportunidades remotas
- Quer focar em vagas com alto match de compatibilidade
- Deseja economizar tempo na análise de vagas

---

## ✅ CHECKLIST RÁPIDO

Antes de usar o sistema:

- [ ] Python 3.8+ instalado
- [ ] Chrome instalado
- [ ] Dependências instaladas (`pip install -r requirements.txt`)
- [ ] Conta LinkedIn ativa
- [ ] Login no LinkedIn feito (para automação)
- [ ] Perfil LinkedIn atualizado
- [ ] Currículo em PDF pronto

---

**Boa sorte com suas candidaturas! 🚀**

_Última atualização: 11/12/2025_
