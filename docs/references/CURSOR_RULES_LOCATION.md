# 📍 Localização Correta de Arquivos de Regras do Cursor

## ⚠️ IMPORTANTE: `.cursorrules` foi DESCONTINUADO

### **Situação Atual:**

- ❌ **`.cursorrules` (na raiz)** - **DESCONTINUADO** pela documentação oficial
- ✅ **`.cursor/rules/` (diretório)** - **FORMA MODERNA E RECOMENDADA**

---

## ✅ FORMA CORRETA (MODERNA)

### **Estrutura Recomendada:**

```
Vagas/
├── .cursor/
│   └── rules/
│       └── context.md          # ✅ Regras de contexto
│       └── (outros arquivos)   # ✅ Cada regra em arquivo separado
├── AGENTS.md                    # ✅ Reconhecido automaticamente
└── README.md
```

### **Vantagens:**

- ✅ **Organização melhor**: Cada regra em arquivo separado
- ✅ **Mais flexível**: Fácil adicionar/remover regras
- ✅ **Forma oficial**: Recomendado pela documentação do Cursor
- ✅ **Melhor manutenção**: Regras organizadas por categoria

---

## ❌ FORMA ANTIGA (DESCONTINUADA)

### **Estrutura Antiga:**

```
Vagas/
├── .cursorrules                # ❌ DESCONTINUADO
├── AGENTS.md
└── README.md
```

### **Por que foi descontinuado:**

- ❌ Tudo em um arquivo único
- ❌ Menos organizado
- ❌ Difícil de manter
- ❌ Não é mais a forma recomendada

---

## 🔄 MIGRAÇÃO

### **O que foi feito:**

1. ✅ **Criado `.cursor/rules/context.md`** - Forma moderna
2. ⚠️ **Mantido `.cursorrules`** - Para compatibilidade (pode ser removido)

### **Recomendação:**

- ✅ **Use `.cursor/rules/context.md`** - Forma moderna
- ⚠️ **`.cursorrules` pode ser removido** - Não é mais necessário

---

## 📋 COMO FUNCIONA

### **Cursor reconhece automaticamente:**

1. ✅ **`AGENTS.md` (MAIÚSCULO)** na raiz
2. ✅ **`.cursor/rules/*.md`** - Todos os arquivos em `.cursor/rules/`
3. ❌ **`.cursorrules`** - Ainda funciona, mas descontinuado

### **Ordem de prioridade:**

1. `AGENTS.md` (mais importante)
2. `.cursor/rules/*.md` (regras organizadas)
3. `.cursorrules` (legado, ainda funciona)

---

## 🎯 RECOMENDAÇÃO FINAL

### **Para este projeto:**

1. ✅ **Mantenha `.cursor/rules/context.md`** - Forma moderna
2. ⚠️ **Remova `.cursorrules`** - Não é mais necessário
3. ✅ **Use `AGENTS.md`** - Reconhecido automaticamente

### **Estrutura Final Recomendada:**

```
Vagas/
├── .cursor/
│   └── rules/
│       └── context.md          # ✅ Regras principais
├── AGENTS.md                    # ✅ Contexto completo
└── README.md
```

---

## 📚 REFERÊNCIAS

- [Documentação Oficial do Cursor - Rules](https://docs.cursor.com/en/context/rules)
- `.cursor/rules/` é a forma moderna e recomendada
- `AGENTS.md` é reconhecido automaticamente

---

_Última atualização: 11/12/2025_
_Baseado na documentação oficial do Cursor IDE_
