# 🤖 GUIA DE INTEGRAÇÃO - VISÃO COMPUTACIONAL

## 📋 VISÃO GERAL

Este sistema integra **Selenium** (automação baseada em seletores) com **Visão Computacional** (browser tools da IA) para criar um sistema de automação robusto com fallback inteligente.

---

## 🎯 COMO FUNCIONA

### **Fluxo Principal**

```
1. Script Python executa (automacao_com_visao_computacional.py)
   ↓
2. Tenta candidatar usando Selenium
   ↓
3. Selenium consegue? → ✅ Continua
   ↓
4. Selenium falha? → ⚠️ Solicita ajuda visual
   ↓
5. IA assume controle usando browser tools
   ↓
6. IA completa a candidatura visualmente
   ↓
7. Script Python continua
```

---

## 🚀 COMO USAR

### **Passo 1: Executar o Script Python**

```bash
python automacao_com_visao_computacional.py
```

O script irá:

- Abrir Chrome automaticamente
- Navegar para vagas remotas
- Tentar candidatar usando Selenium
- **Quando falhar, pausar e solicitar ajuda**

### **Passo 2: Quando o Script Pausar**

Quando você ver esta mensagem:

```
🔍 SOLICITANDO AJUDA DE VISÃO COMPUTACIONAL
URL atual: https://www.linkedin.com/jobs/view/...
Contexto: {...}
⏳ Aguardando intervenção visual...
```

**A IA deve:**

1. **Ler o contexto:**

   ```python
   # A IA deve ler o arquivo contexto_ajuda_visual.json
   # que contém URL, ação necessária e dados do currículo
   ```

2. **Navegar para a URL:**

   ```python
   # Usar browser_navigate() com a URL do contexto
   mcp_cursor-ide-browser_browser_navigate(url=contexto['url'])
   ```

3. **Ver a página:**

   ```python
   # Capturar snapshot para ver o que está na tela
   snapshot = mcp_cursor-ide-browser_browser_snapshot()
   ```

4. **Identificar elementos:**
   - Procurar botões: "Candidatura Simplificada", "Enviar", "Próximo"
   - Procurar campos: email, telefone, nome
   - Usar o snapshot para encontrar os elementos

5. **Interagir:**

   ```python
   # Clicar em botão
   mcp_cursor-ide-browser_browser_click(
       element="Botão Candidatura Simplificada",
       ref="ref_do_elemento_do_snapshot"
   )

   # Preencher campo
   mcp_cursor-ide-browser_browser_type(
       element="Campo de email",
       ref="ref_do_campo",
       text="ti@harryschlorke.com"
   )
   ```

6. **Completar ação:**
   - Após clicar/preencher, verificar se funcionou
   - Se aparecer novo formulário, repetir processo
   - Quando candidatura estiver completa, pressionar Enter no terminal

---

## 📊 ESTRUTURA DE ARQUIVOS

### **1. `automacao_com_visao_computacional.py`**

Script principal que:

- Executa automação Selenium
- Detecta quando precisa de ajuda
- Cria arquivo de contexto
- Aguarda intervenção da IA

### **2. `assistente_visual_ia.py`**

Script auxiliar que:

- Lê contexto do arquivo JSON
- Fornece instruções para a IA
- Pode ser usado como referência

### **3. `contexto_ajuda_visual.json`**

Arquivo criado automaticamente contendo:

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

## 🔍 AÇÕES SUPORTADAS

### **1. `encontrar_botao_candidatura`**

**Quando:** Selenium não encontra o botão "Candidatura Simplificada"

**O que fazer:**

1. Navegar para URL
2. Capturar snapshot
3. Procurar botão no snapshot
4. Clicar no botão

### **2. `encontrar_botao_submit`**

**Quando:** Formulário foi preenchido, mas botão de enviar não foi encontrado

**O que fazer:**

1. Capturar snapshot da página atual
2. Procurar botão "Enviar", "Submeter", "Finalizar"
3. Clicar no botão

### **3. `preencher_formulario`**

**Quando:** Formulário precisa ser preenchido manualmente

**O que fazer:**

1. Capturar snapshot
2. Identificar campos (email, telefone, nome)
3. Preencher cada campo usando dados do currículo
4. Clicar em "Próximo" ou "Enviar"

### **4. `erro_selenium`**

**Quando:** Erro genérico no Selenium

**O que fazer:**

1. Navegar para URL
2. Analisar o problema
3. Resolver manualmente usando browser tools

---

## 💡 EXEMPLO PRÁTICO

### **Cenário: Botão não encontrado**

**1. Script Python detecta problema:**

```python
# Selenium tenta encontrar botão, falha
# Cria contexto_ajuda_visual.json
# Pausa e aguarda
```

**2. IA lê o contexto:**

```python
with open("contexto_ajuda_visual.json") as f:
    contexto = json.load(f)
# contexto['url'] = "https://www.linkedin.com/jobs/view/4274373847"
# contexto['contexto']['acao'] = "encontrar_botao_candidatura"
```

**3. IA navega e vê a página:**

```python
# Navegar
browser_navigate(url=contexto['url'])

# Ver página
snapshot = browser_snapshot()
# snapshot mostra a página com todos os elementos
```

**4. IA identifica o botão:**

```python
# No snapshot, procurar por:
# - "Candidatura Simplificada"
# - Botão azul grande
# - Elemento clicável

# Encontrar ref do elemento no snapshot
```

**5. IA clica:**

```python
browser_click(
    element="Botão Candidatura Simplificada",
    ref="ref_do_botao_no_snapshot"
)
```

**6. IA verifica resultado:**

```python
# Aguardar 2-3 segundos
# Capturar novo snapshot
# Verificar se formulário apareceu ou candidatura foi concluída
```

**7. IA marca como concluído:**

```python
# Pressionar Enter no terminal Python
# Script continua para próxima vaga
```

---

## 📝 DADOS DO CURRÍCULO

O sistema extrai automaticamente do PDF:

```python
{
    "nome": "Harry Schlorke",
    "email": "ti@harryschlorke.com",
    "telefone": "",  # Se disponível no PDF
    "localizacao": "Porto Alegre, RS",
    "experiencia": [...],
    "tecnologias": ["React", "Next.js", ...],
    "certificacoes": [...],
    "portfolio": "harryschlorke.com",
    "github": "github.com/Schlorke"
}
```

**Uso:**

- Preencher campos de formulário
- Usar em mensagens personalizadas
- Referenciar em candidaturas

---

## ⚠️ LIMITAÇÕES E CUIDADOS

### **Limitações**

1. **LinkedIn pode detectar automação**
   - Use pausas entre ações
   - Não abuse do sistema
   - Respeite rate limits

2. **Browser tools podem ser lentos**
   - Snapshot pode demorar
   - Cliques podem ter delay
   - Paciência é necessária

3. **Formulários complexos**
   - Alguns podem precisar de múltiplas etapas
   - Pode haver CAPTCHAs
   - Alguns campos podem ser obrigatórios

### **Cuidados**

- ✅ Sempre verificar se ação foi concluída
- ✅ Aguardar carregamento entre ações
- ✅ Usar dados corretos do currículo
- ✅ Não repetir ações desnecessariamente

---

## 🔄 FLUXO COMPLETO DE EXECUÇÃO

```
┌─────────────────────────────────────┐
│ 1. Executar script Python          │
│    python automacao_com_visao...   │
└─────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ 2. Script tenta Selenium           │
│    - Navega para vaga               │
│    - Procura botão                  │
└─────────────────────────────────────┘
           │
           ├─✅ Sucesso → Continua
           │
           └─❌ Falha
                  │
                  ▼
┌─────────────────────────────────────┐
│ 3. Cria contexto_ajuda_visual.json  │
│    - URL                            │
│    - Ação necessária                │
│    - Dados do currículo             │
└─────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ 4. Script pausa e aguarda           │
│    "Pressione Enter após..."        │
└─────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ 5. IA assume controle               │
│    - Lê contexto                    │
│    - Navega para URL                │
│    - Captura snapshot               │
│    - Identifica elementos           │
│    - Clica/preenche                 │
└─────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ 6. IA pressiona Enter               │
│    Script continua                  │
└─────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│ 7. Próxima vaga ou finaliza         │
└─────────────────────────────────────┘
```

---

## 🎯 CHECKLIST PARA IA

Quando o script solicitar ajuda visual:

- [ ] Ler `contexto_ajuda_visual.json`
- [ ] Identificar ação necessária
- [ ] Navegar para URL usando `browser_navigate()`
- [ ] Capturar snapshot usando `browser_snapshot()`
- [ ] Identificar elementos necessários no snapshot
- [ ] Clicar em botões usando `browser_click()`
- [ ] Preencher campos usando `browser_type()` com dados do currículo
- [ ] Verificar se ação foi concluída (novo snapshot)
- [ ] Se houver mais etapas, repetir processo
- [ ] Quando completo, pressionar Enter no terminal Python
- [ ] Aguardar script continuar

---

## 📚 REFERÊNCIAS

- **Browser Tools MCP**: Documentação das ferramentas de browser
- **Selenium**: Documentação do Selenium WebDriver
- **agents.md**: Documentação técnica completa do sistema
- **README.md**: Visão geral do projeto

---

**Sistema pronto para uso! A IA agora pode intervir visualmente quando o Selenium falhar! 🚀**
