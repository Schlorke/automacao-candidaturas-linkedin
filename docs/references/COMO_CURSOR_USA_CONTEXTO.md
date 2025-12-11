# 🔍 Como o Cursor IDE Usa Contexto

## ❓ Por que o Cursor pode não estar usando `agents.md` automaticamente?

### **Problema Identificado:**

O Cursor IDE **não carrega automaticamente** o arquivo `agents.md` como contexto. Ele precisa ser:

1. **Mencionado explicitamente** com `@agents.md`
2. **Aberto no editor** (arquivos abertos são incluídos)
3. **Referenciado em `.cursorrules`** (arquivo de configuração)

---

## ✅ SOLUÇÕES IMPLEMENTADAS

### **1. Arquivo `.cursorrules` Criado**

Criamos o arquivo `.cursorrules` na raiz que:

- ✅ Referencia `agents.md` explicitamente
- ✅ Instrui o Cursor a sempre consultar `agents.md` primeiro
- ✅ Define regras para usar a documentação organizada

### **2. Como Usar `agents.md` no Cursor**

#### **Opção 1: Mencionar Explicitamente** ⭐ RECOMENDADO

```
@agents.md Como funciona o sistema de match score?
```

#### **Opção 2: Abrir o Arquivo**

- Abra `agents.md` no editor
- Arquivos abertos são automaticamente incluídos no contexto

#### **Opção 3: Usar `.cursorrules`**

- O arquivo `.cursorrules` já foi criado
- Ele instrui o Cursor a sempre consultar `agents.md`

---

## 🔍 Verificando se Está Funcionando

### **Teste 1: Verificar Contexto Usado**

1. Passe o mouse sobre o indicador de contexto (rosca)
2. Deve mostrar arquivos incluídos
3. Se `agents.md` não aparecer, use `@agents.md` explicitamente

### **Teste 2: Prompt de Teste**

```
@agents.md Qual é o algoritmo de match score usado no sistema?
```

Se a IA responder corretamente, está funcionando!

### **Teste 3: Verificar `.cursorrules`**

O arquivo `.cursorrules` deve estar na raiz e conter referências a `agents.md`.

---

## 📋 ESTRATÉGIAS PARA GARANTIR CONTEXTO

### **1. Sempre Mencionar `@agents.md` em Prompts Importantes**

```
@agents.md @README.md Como executar a automação completa?
```

### **2. Abrir Arquivos Relevantes**

- Abra `agents.md` em uma aba
- Abra `README.md` em outra aba
- Arquivos abertos são incluídos automaticamente

### **3. Usar `.cursorrules`**

O arquivo `.cursorrules` já está configurado para:

- Referenciar `agents.md`
- Instruir consulta à documentação
- Definir estrutura do projeto

---

## 🎯 MELHORES PRÁTICAS

### **Para Garantir Contexto Completo:**

1. **Sempre use `@agents.md`** em prompts importantes
2. **Mantenha `agents.md` aberto** no editor
3. **Use `.cursorrules`** para configuração permanente
4. **Mencione arquivos específicos** quando necessário: `@docs/guides/GUIA_EXECUCAO_AUTOMACAO.md`

### **Exemplo de Prompt Completo:**

```
@agents.md @docs/guides/GUIA_EXECUCAO_AUTOMACAO.md
Como executar a automação com fallback visual?
```

---

## 🔧 CONFIGURAÇÃO DO CURSOR

### **Arquivos de Configuração:**

1. **`.cursorrules`** ✅ Criado
   - Instrui o Cursor a usar `agents.md`
   - Define regras de contexto

2. **`agents.md`** ✅ Na raiz
   - Contexto completo do sistema
   - Mapa de documentação

3. **Estrutura organizada** ✅
   - `docs/` com documentação categorizada
   - `src/` com código fonte
   - `data/` com logs

---

## 📊 O QUE O CURSOR INCLUI AUTOMATICAMENTE

### **Sempre Incluído:**

- ✅ Arquivos abertos no editor
- ✅ Arquivos mencionados com `@`
- ✅ Arquivos referenciados em `.cursorrules`

### **NÃO Incluído Automaticamente:**

- ❌ Arquivos fechados (mesmo que importantes)
- ❌ Arquivos não mencionados
- ❌ Arquivos em subpastas profundas (sem menção)

---

## 💡 DICA IMPORTANTE

**O Cursor não lê `agents.md` automaticamente apenas por estar na raiz.**

Você precisa:

1. ✅ **Mencionar explicitamente**: `@agents.md`
2. ✅ **Abrir o arquivo** no editor
3. ✅ **Usar `.cursorrules`** (já configurado)

---

## 🎯 RECOMENDAÇÃO FINAL

### **Para Garantir que `agents.md` seja sempre usado:**

1. **Mantenha `agents.md` aberto** em uma aba do editor
2. **Use `@agents.md`** em prompts importantes
3. **O `.cursorrules`** já está configurado para referenciar

### **Exemplo de Uso:**

```
@agents.md Preciso entender como funciona o sistema de match score.
```

Isso garante que o Cursor inclua o arquivo no contexto!

---

_Última atualização: 11/12/2025_
