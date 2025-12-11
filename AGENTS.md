# 🤖 AGENTS.MD - Sistema de Automação de Candidaturas LinkedIn

> **⚠️ ATENÇÃO: Este arquivo (`agents.md` minúsculo) NÃO é reconhecido automaticamente pelo Cursor!**
> **✅ Use `AGENTS.md` (MAIÚSCULO) que está na raiz - ele É reconhecido automaticamente!**

Este arquivo é mantido para compatibilidade. O arquivo principal é `AGENTS.md` (maiúsculo).

---

## 📋 VISÃO GERAL DO SISTEMA

Este repositório contém um **sistema inteligente de automação de candidaturas** para vagas no LinkedIn, focado em vagas remotas de desenvolvimento Full Stack. O sistema utiliza análise de match score, priorização inteligente e automação com Selenium (com fallback de visão computacional) para otimizar o processo de candidatura.

---

## 🗂️ ESTRUTURA DO PROJETO

```
Vagas/
├── AGENTS.md                   # Este arquivo (contexto para IA) - RECONHECIDO AUTOMATICAMENTE PELO CURSOR
├── README.md                    # Documentação principal do projeto
├── src/                         # Código fonte
│   ├── automacao_candidaturas_otimizada.py
│   ├── automacao_com_visao_computacional.py  # ⭐ Principal com fallback visual
│   ├── automacao_candidaturas.py
│   ├── automacao_selenium_linkedin.py
│   ├── executar_automacao_remotas.py
│   ├── assistente_visual_ia.py
│   └── exemplo_intervencao_ia.py
├── docs/                        # Documentação organizada
│   ├── guides/                 # Guias práticos
│   ├── strategies/             # Estratégias e templates
│   ├── references/             # Referências técnicas
│   └── templates/              # Templates reutilizáveis
├── data/                       # Logs e relatórios gerados
│   ├── log_candidaturas.json
│   └── relatorio_vagas_remotas.txt
└── assets/                     # Arquivos estáticos
    └── harry-schlorke-curriculo.pdf
```

---

## 📚 MAPA DE DOCUMENTAÇÃO

### **🔍 Quando precisar consultar documentação:**

#### **Para entender como usar o sistema:**

- **`docs/guides/GUIA_EXECUCAO_AUTOMACAO.md`** - Guia passo a passo completo
- **`docs/guides/CHECKLIST_CANDIDATURAS.md`** - Checklist de execução
- **`README.md`** - Visão geral e instalação

#### **Para entender a estratégia de candidatura:**

- **`docs/strategies/ESTRATEGIA_CANDIDATURA_LINKEDIN.md`** - Estratégia completa
- **`docs/strategies/TEMPLATES_MENSAGENS.md`** - Templates de mensagens
- **`docs/strategies/ACOES_IMEDIATAS.md`** - Ações prioritárias

#### **Para entender integração com visão computacional:**

- **`docs/guides/GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md`** - Guia completo
- **`docs/references/RESUMO_INTEGRACAO_VISAO_COMPUTACIONAL.md`** - Resumo executivo
- **`src/exemplo_intervencao_ia.py`** - Exemplos de código

#### **Para resolver problemas técnicos:**

- **`docs/guides/LIMITACAO_AUTOMACAO.md`** - Limitações conhecidas
- **`docs/guides/SOLUCAO_FINAL.md`** - Soluções para problemas
- **`docs/guides/EXPLICACAO_WARNINGS.md`** - Explicação de warnings

#### **Para entender detalhes técnicos:**

- **`docs/references/AUTOMACAO_VAGAS_REMOTAS.md`** - Documentação técnica
- **`docs/references/README_AUTOMACAO.md`** - README de automação
- **`docs/references/CONVENCAO_NOMENCLATURA.md`** - Convenções de nomenclatura de arquivos

#### **Índice completo da documentação:**

- **`docs/README.md`** - Índice navegável de toda documentação

---

## 🎯 PROPÓSITO DO SISTEMA

O sistema foi desenvolvido para:

- **Automatizar a análise** de vagas remotas no LinkedIn
- **Calcular match score** baseado em tecnologias e requisitos
- **Priorizar vagas** com maior probabilidade de sucesso
- **Facilitar candidaturas** em massa de forma inteligente
- **Gerar relatórios** e logs das candidaturas realizadas

---

## 🏗️ ARQUITETURA DO SISTEMA

### **Componentes Principais**

#### 1. **Módulo de Análise** (`src/executar_automacao_remotas.py`)

- **Função**: Analisa vagas remotas e calcula match score
- **Entrada**: Lista de vagas do LinkedIn
- **Processamento**:
  - Extrai informações (título, empresa, localização, descrição)
  - Calcula match score baseado em tecnologias
  - Aplica penalidades para tecnologias não compatíveis
  - Prioriza vagas por score
- **Saída**: Relatório em texto (`data/relatorio_vagas_remotas.txt`) e log JSON (`data/log_candidaturas.json`)

#### 2. **Módulo de Automação Selenium** (`src/automacao_candidaturas_otimizada.py`)

- **Função**: Automação completa de candidaturas usando Selenium
- **Tecnologias**: Selenium WebDriver, Chrome
- **Processo**: Navegação → Extração → Análise → Candidatura → Log

#### 3. **Módulo com Visão Computacional** (`src/automacao_com_visao_computacional.py`) ⭐ PRINCIPAL

- **Função**: Automação com fallback inteligente de visão computacional
- **Quando Selenium falha**: Cria `data/contexto_ajuda_visual.json` e solicita intervenção da IA
- **IA assume controle**: Usa browser tools para clicar/preencher visualmente
- **Vantagem**: Sistema mais robusto que funciona mesmo quando seletores falham
- **📖 Documentação**: `docs/guides/GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md`

#### 4. **Módulo de Análise de Match** (`src/automacao_candidaturas.py`)

- **Função**: Classe utilitária para cálculo de match score
- **Algoritmo**: Score base (50) + Tecnologias positivas - Penalidades + Bônus

#### 5. **Módulo de Automação Básica** (`src/automacao_selenium_linkedin.py`)

- **Função**: Automação simplificada para candidaturas específicas
- **Uso**: Para vagas pré-identificadas com URLs conhecidas

---

## 🧮 ALGORITMO DE MATCH SCORE

### **Tecnologias que Aumentam Score (Pontos Positivos)**

```python
tech_scores = {
    "react": 25,
    "next.js": 25,
    "nextjs": 25,
    "typescript": 20,
    "node.js": 20,
    "nodejs": 20,
    "postgresql": 15,
    "prisma": 15,
    "full stack": 20,
    "fullstack": 20,
    "backend": 15,
    "frontend": 12,
    "javascript": 15,
    "remoto": 10  # Bônus
}
```

### **Penalidades (Pontos Negativos)**

```python
penalidades = {
    "senior": -25,      # Nível acima do perfil
    "sênior": -25,
    ".net": -20,        # Stack não compatível
    "java": -15,        # Se não tiver JavaScript
    "ruby": -20,
    "rails": -20,
    "jde": -30          # Sistema específico
}
```

### **Cálculo Final**

```
Score Final = Base (50) + Tecnologias Positivas - Penalidades + Bônus
Score Final = min(100, max(0, Score Final))
```

### **Filtros Aplicados**

- **Match mínimo**: 70% (configurável)
- **Candidatura simplificada**: Preferida
- **Vagas antigas**: Ignoradas (>6 meses)
- **Número de candidatos**: Prioriza <25 candidatos

---

## 🔄 FLUXO DE EXECUÇÃO

### **Fluxo Completo do Sistema**

```
1. INICIALIZAÇÃO
   ├─ Configurar Selenium WebDriver
   ├─ Carregar critérios de match
   └─ Inicializar logs

2. BUSCA DE VAGAS
   ├─ Navegar para LinkedIn Jobs
   ├─ Aplicar filtros (Remoto, Full Stack)
   ├─ Extrair lista de vagas
   └─ Obter detalhes de cada vaga

3. ANÁLISE E SCORING
   ├─ Para cada vaga:
   │  ├─ Extrair título, descrição, localização
   │  ├─ Calcular match score
   │  ├─ Verificar número de candidatos
   │  ├─ Verificar data de publicação
   │  └─ Verificar tipo de candidatura
   └─ Filtrar vagas (match ≥70%)

4. PRIORIZAÇÃO
   ├─ Ordenar por match score (decrescente)
   ├─ Priorizar vagas recentes (<24h)
   ├─ Priorizar poucos candidatos (<25)
   └─ Priorizar candidatura simplificada

5. CANDIDATURA
   ├─ Para cada vaga priorizada:
   │  ├─ Navegar para página da vaga
   │  ├─ Tentar localizar botão via Selenium
   │  ├─ Se falhar: Criar data/contexto_ajuda_visual.json
   │  ├─ IA assume: Navegar → Ver → Clicar
   │  ├─ Preencher formulário (se necessário)
   │  ├─ Submeter candidatura
   │  └─ Registrar em log
   └─ Salvar log JSON

6. RELATÓRIO
   ├─ Gerar relatório em texto
   ├─ Salvar log JSON
   └─ Exibir estatísticas
```

---

## 📊 ESTRUTURA DE DADOS

### **Classe VagaRemota**

```python
@dataclass
class VagaRemota:
    titulo: str                    # Título da vaga
    empresa: str                   # Nome da empresa
    localizacao: str               # Localização (ex: "Brasil (Remoto)")
    match_score: int               # Score de 0-100
    status: str                    # Status no LinkedIn
    link: str                      # URL da vaga
    candidatura_simplificada: bool # Se tem candidatura rápida
    prioridade: str                # MÁXIMA, ALTA, MÉDIA, BAIXA
    observacoes: str               # Notas adicionais
```

### **Estrutura do Log JSON** (`data/log_candidaturas.json`)

```json
{
  "data": "2025-12-11T00:59:15.600836",
  "vagas_analisadas": [...],
  "vagas_para_candidatar": [...],
  "vagas_candidatadas": [...]
}
```

### **Estrutura do Contexto de Ajuda Visual** (`data/contexto_ajuda_visual.json`)

```json
{
  "url": "https://www.linkedin.com/jobs/view/...",
  "contexto": {
    "acao": "encontrar_botao_candidatura",
    "vaga": {...},
    "match": 90
  },
  "dados_curriculo": {
    "nome": "Harry Schlorke",
    "email": "ti@harryschlorke.com",
    ...
  }
}
```

---

## 🛠️ TECNOLOGIAS UTILIZADAS

### **Bibliotecas Python**

- **Selenium**: Automação de navegador
- **webdriver-manager**: Gerenciamento automático de drivers
- **PyPDF2** (opcional): Extração de dados do currículo
- **dataclasses**: Estruturas de dados
- **json**: Serialização de logs
- **datetime**: Timestamps

### **Ferramentas**

- **Chrome WebDriver**: Navegador automatizado
- **Browser Tools MCP**: Visão computacional (via IA)
- **LinkedIn Jobs**: Fonte de dados (via scraping)

---

## ⚙️ CONFIGURAÇÕES E PARÂMETROS

### **Parâmetros Ajustáveis**

```python
CONFIG = {
    "min_match_score": 70,        # Match mínimo para candidatar
    "prefer_simplified": True,     # Preferir candidatura simplificada
    "max_candidates": 50,          # Máximo de candidatos aceito
    "max_age_days": 7,             # Máximo de dias desde publicação
    "wait_time": 3,                # Tempo de espera entre ações (segundos)
    "technologies": [              # Tecnologias prioritárias
        "React", "Next.js", "TypeScript",
        "Node.js", "PostgreSQL", "Prisma"
    ],
    "avoid_technologies": [        # Tecnologias a evitar
        ".NET", "Java", "Ruby"
    ],
    "avoid_levels": [              # Níveis a evitar
        "Senior", "Sênior"
    ]
}
```

---

## 🔍 LIMITAÇÕES E DESAFIOS

### **Limitações Técnicas**

1. **Proteção do LinkedIn**
   - Botões de candidatura protegidos por JavaScript dinâmico
   - Elementos carregados assincronamente
   - Possível detecção de automação
   - **Solução**: Fallback de visão computacional

2. **Autenticação**
   - Requer login manual no LinkedIn
   - Sessões podem expirar
   - CAPTCHAs podem aparecer

3. **Rate Limiting**
   - LinkedIn pode limitar ações automatizadas
   - Necessário pausas entre candidaturas
   - Risco de bloqueio temporário

### **Soluções Implementadas**

- **Modo manual**: Sistema permite candidatura manual quando automação falha
- **Visão computacional**: IA assume controle quando Selenium falha
- **Logs detalhados**: Registro de todas as ações para debug
- **Pausas inteligentes**: Delays entre ações para evitar detecção
- **Fallback**: Sistema continua mesmo se uma vaga falhar

**📖 Documentação**: `docs/guides/LIMITACAO_AUTOMACAO.md`

---

## 🎯 CASOS DE USO

### **Caso 1: Análise Inicial de Vagas**

```bash
python src/executar_automacao_remotas.py
```

- Analisa vagas disponíveis
- Calcula match scores
- Gera relatório em `data/relatorio_vagas_remotas.txt`
- **Não faz candidaturas**

**📖 Documentação**: `docs/guides/GUIA_EXECUCAO_AUTOMACAO.md`

### **Caso 2: Automação Completa com Fallback Visual** ⭐ RECOMENDADO

```bash
python src/automacao_com_visao_computacional.py
```

- Busca vagas remotas
- Analisa e filtra
- Tenta candidatar via Selenium
- **Se falhar**: IA assume controle visualmente
- Candidata automaticamente
- Gera logs

**📖 Documentação**: `docs/guides/GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md`

### **Caso 3: Automação Básica (Selenium apenas)**

```bash
python src/automacao_candidaturas_otimizada.py
```

- Busca vagas remotas
- Analisa e filtra
- Candidata via Selenium (sem fallback visual)

### **Caso 4: Candidatura em Vagas Específicas**

```bash
python src/automacao_selenium_linkedin.py
```

- Candidata para vagas pré-configuradas
- URLs hardcoded no código
- Processo mais rápido

---

## 📚 CONTEXTO PARA IA

### **Informações Importantes para Agentes de IA**

1. **Perfil do Candidato**
   - Full Stack Developer
   - Stack: React, Next.js, TypeScript, Node.js, PostgreSQL
   - Nível: Júnior/Pleno
   - Localização preferida: Remoto (Brasil)
   - Experiência: 1 ano (Edenred Brasil)
   - Currículo: `assets/harry-schlorke-curriculo.pdf`

2. **Objetivos do Sistema**
   - Maximizar match score
   - Priorizar vagas remotas
   - Otimizar tempo de candidatura
   - Aumentar taxa de resposta

3. **Estratégia de Candidatura**
   - Qualidade > Quantidade
   - Match mínimo: 70%
   - Foco em candidatura simplificada
   - Priorizar vagas recentes

4. **Arquivos de Referência**
   - **Templates**: `docs/strategies/TEMPLATES_MENSAGENS.md`
   - **Estratégia**: `docs/strategies/ESTRATEGIA_CANDIDATURA_LINKEDIN.md`
   - **Checklist**: `docs/guides/CHECKLIST_CANDIDATURAS.md`

---

## 🔄 INTERVENÇÃO VISUAL DA IA

### **Quando o Script Solicita Ajuda**

O script `src/automacao_com_visao_computacional.py` cria `data/contexto_ajuda_visual.json` quando:

- Selenium não encontra botão de candidatura
- Formulário precisa ser preenchido
- Erro genérico no Selenium

### **O que a IA deve fazer:**

1. **Ler contexto**: `data/contexto_ajuda_visual.json`
2. **Navegar**: Usar `browser_navigate()` com URL do contexto
3. **Ver página**: Usar `browser_snapshot()` para capturar elementos
4. **Identificar**: Procurar botões/campos no snapshot
5. **Interagir**: Usar `browser_click()` e `browser_type()`
6. **Verificar**: Capturar novo snapshot para confirmar
7. **Continuar**: Pressionar Enter no terminal Python

**📖 Documentação completa**: `docs/guides/GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md`
**📝 Exemplos de código**: `src/exemplo_intervencao_ia.py`

---

## 📈 MÉTRICAS E INDICADORES

### **Métricas Coletadas**

- **Total de vagas analisadas**
- **Vagas com match ≥70%**
- **Vagas com match ≥85%**
- **Match médio geral**
- **Taxa de candidatura** (candidatadas / analisadas)
- **Vagas com candidatura simplificada**
- **Vagas recém-publicadas (<24h)**

### **Relatórios Gerados**

1. **Relatório em Texto** (`data/relatorio_vagas_remotas.txt`)
   - Lista completa de vagas
   - Estatísticas gerais
   - Vagas prioritárias destacadas

2. **Log JSON** (`data/log_candidaturas.json`)
   - Estrutura completa de dados
   - Timestamps
   - Status de cada vaga

---

## 🔐 SEGURANÇA E PRIVACIDADE

### **Considerações**

- **Dados pessoais**: Sistema não armazena credenciais
- **Sessões**: Requer login manual (não automatiza login)
- **Logs**: Contêm apenas informações públicas de vagas
- **Termos de uso**: Usuário é responsável por cumprir ToS do LinkedIn

---

## 🚀 MELHORIAS FUTURAS

### **Funcionalidades Planejadas**

1. **Machine Learning**
   - Treinar modelo para prever taxa de sucesso
   - Ajustar match score baseado em histórico

2. **Integração com APIs**
   - LinkedIn API oficial (quando disponível)
   - Redução de scraping

3. **Dashboard Web**
   - Interface visual para acompanhamento
   - Gráficos de métricas
   - Gerenciamento de candidaturas

4. **Notificações**
   - Alertas de novas vagas
   - Atualizações de status
   - Lembretes de follow-up

5. **Multi-plataforma**
   - Suporte para outras plataformas (Indeed, Glassdoor)
   - Agregação de vagas

---

## 📖 REFERÊNCIAS RÁPIDAS

### **Documentação por Necessidade**

| Necessidade             | Arquivo                                              |
| ----------------------- | ---------------------------------------------------- |
| Como usar o sistema     | `docs/guides/GUIA_EXECUCAO_AUTOMACAO.md`             |
| Integração visual       | `docs/guides/GUIA_INTEGRACAO_VISAO_COMPUTACIONAL.md` |
| Estratégia completa     | `docs/strategies/ESTRATEGIA_CANDIDATURA_LINKEDIN.md` |
| Templates de mensagens  | `docs/strategies/TEMPLATES_MENSAGENS.md`             |
| Checklist de execução   | `docs/guides/CHECKLIST_CANDIDATURAS.md`              |
| Limitações conhecidas   | `docs/guides/LIMITACAO_AUTOMACAO.md`                 |
| Soluções para problemas | `docs/guides/SOLUCAO_FINAL.md`                       |
| Documentação técnica    | `docs/references/AUTOMACAO_VAGAS_REMOTAS.md`         |
| Resumo executivo        | `docs/references/RESUMO_EXECUTIVO.md`                |
| Índice completo         | `docs/README.md`                                     |

---

## 🎓 CONCLUSÃO

Este sistema é uma **ferramenta de automação inteligente** que combina:

- Análise de dados (match scoring)
- Automação web (Selenium)
- Visão computacional (fallback da IA)
- Priorização inteligente
- Geração de relatórios

O objetivo é **otimizar o processo de busca de emprego** para desenvolvedores Full Stack, focando em vagas remotas com alto match de compatibilidade.

---

## ⚠️ IMPORTANTE PARA AGENTES DE IA

**Sempre consulte a documentação antes de fazer suposições:**

1. ✅ **LEIA `AGENTS.md` (este arquivo) PRIMEIRO** - Contexto completo do sistema
2. ✅ Verifique `docs/` para guias e estratégias
3. ✅ Consulte `README.md` para visão geral
4. ✅ Verifique `data/` para logs e contexto de ajuda
5. ✅ Não invente funcionalidades - consulte a documentação

**Evite alucinações consultando a documentação organizada!**

---

_Documento criado para fornecer contexto completo sobre o sistema para agentes de IA_
_Última atualização: 11/12/2025_
_Estrutura organizada seguindo padrões de documentação de projetos_
**Este arquivo é reconhecido automaticamente pelo Cursor IDE quando nomeado como `AGENTS.md` (maiúsculo)**
