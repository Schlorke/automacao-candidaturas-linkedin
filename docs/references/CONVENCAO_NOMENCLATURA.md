# 📝 Convenção de Nomenclatura de Arquivos

## 🤔 `agents.md` vs `AGENTS.md` - Qual é o correto?

### **Resposta Curta:**

**Ambos funcionam**, mas **`agents.md` (minúsculo) é mais comum e recomendado** para projetos modernos.

---

## 📊 Análise Técnica

### **1. Sensibilidade a Maiúsculas/Minúsculas (Case Sensitivity)**

#### **Windows (Case-Insensitive por padrão):**

- ✅ `agents.md` e `AGENTS.md` são tratados como o **mesmo arquivo**
- ✅ Ambos funcionam perfeitamente
- ⚠️ Mas pode causar confusão em repositórios Git

#### **Linux/macOS (Case-Sensitive):**

- ⚠️ `agents.md` e `AGENTS.md` são **arquivos diferentes**
- ⚠️ Pode causar problemas em repositórios compartilhados
- ⚠️ Links e referências podem quebrar

#### **Git (Case-Sensitive):**

- ⚠️ Git diferencia maiúsculas de minúsculas
- ⚠️ Renomear `agents.md` → `AGENTS.md` pode ser visto como deletar e criar novo arquivo
- ⚠️ Pode causar problemas em histórico

---

## 🏆 Padrões da Indústria

### **Convenções Comuns:**

#### **1. README.md (Sempre Maiúsculo)**

- ✅ **Padrão universal**: `README.md` é sempre maiúsculo
- ✅ Todos os projetos usam `README.md` (nunca `readme.md`)
- ✅ É a única exceção universalmente aceita

#### **2. Outros Arquivos de Documentação**

- ✅ **Minúsculo é mais comum**: `changelog.md`, `contributing.md`, `license.md`
- ✅ **Minúsculo é mais portável**: Funciona melhor em todos os sistemas
- ✅ **Minúsculo é mais moderno**: Projetos recentes preferem minúsculo

#### **3. Arquivos Específicos de IA**

- ✅ **`agents.md`** (minúsculo) - Mais comum em projetos modernos
- ⚠️ **`AGENTS.md`** (maiúsculo) - Menos comum, mas válido
- ✅ **`CONTRIBUTING.md`** - Alguns projetos usam maiúsculo para arquivos importantes

---

## 📚 Exemplos de Projetos Reais

### **Projetos que usam minúsculo:**

- ✅ **GitHub**: `contributing.md`, `changelog.md`, `license.md`
- ✅ **Python**: `contributing.md`, `changelog.md`
- ✅ **Node.js**: `contributing.md`, `changelog.md`

### **Projetos que usam maiúsculo:**

- ✅ **README.md** - Sempre maiúsculo (padrão universal)
- ⚠️ Alguns projetos usam `LICENSE`, `CHANGELOG` (mas são menos comuns)

### **Arquivos de IA/Agentes:**

- ✅ **`agents.md`** - Mais comum em projetos modernos
- ⚠️ **`AGENTS.md`** - Menos comum, mas aceitável

---

## 🎯 Recomendação para Este Projeto

### **✅ Use `agents.md` (minúsculo) porque:**

1. **✅ Mais portável**: Funciona melhor em todos os sistemas
2. **✅ Mais moderno**: Segue tendências atuais
3. **✅ Mais consistente**: Outros arquivos de documentação também são minúsculos
4. **✅ Menos problemas**: Evita confusão em Git e sistemas case-sensitive
5. **✅ Padrão emergente**: Projetos modernos de IA usam minúsculo

### **⚠️ `AGENTS.md` (maiúsculo) seria aceitável se:**

- Você quisesse seguir o padrão de `README.md`
- Você estivesse em um ambiente 100% Windows
- Você quisesse destacar a importância do arquivo

---

## 🔍 Verificação Prática

### **Teste no seu sistema:**

```bash
# Windows (case-insensitive)
# Ambos apontam para o mesmo arquivo
ls agents.md
ls AGENTS.md

# Linux/macOS (case-sensitive)
# São arquivos diferentes
ls agents.md  # Existe
ls AGENTS.md  # Não existe (se você criou como agents.md)
```

### **Teste no Git:**

```bash
# Git diferencia maiúsculas
git ls-files | grep -i agents
# Mostra apenas o arquivo que realmente existe
```

---

## 📋 Convenção Recomendada para Este Projeto

### **Arquivos na Raiz:**

```
✅ README.md          (sempre maiúsculo - padrão universal)
✅ agents.md          (minúsculo - recomendado)
✅ LICENSE            (maiúsculo - comum)
✅ CHANGELOG.md       (maiúsculo - comum, mas minúsculo também funciona)
```

### **Arquivos em `docs/`:**

```
✅ docs/README.md     (maiúsculo - segue padrão)
✅ docs/guides/*.md    (maiúsculo - para consistência com outros)
✅ docs/strategies/*.md (maiúsculo - para consistência)
```

---

## 🎓 Conclusão

### **Para `agents.md`:**

**✅ Use `agents.md` (minúsculo)** porque:

- É mais portável
- É mais moderno
- Evita problemas em sistemas case-sensitive
- Segue tendências atuais

**⚠️ `AGENTS.md` (maiúsculo) também funciona**, mas:

- É menos comum
- Pode causar confusão em Git
- Não segue tendências modernas

### **Regra Geral:**

- **`README.md`**: Sempre maiúsculo (padrão universal)
- **Outros arquivos**: Prefira minúsculo para portabilidade
- **Arquivos importantes**: Podem ser maiúsculos se quiser destacar

---

## 📚 Referências

- [Git Case Sensitivity](https://git-scm.com/docs/git-config#Documentation/git-config.txt-coreignoreCase)
- [Windows Case Sensitivity](https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity)
- [GitHub Documentation Conventions](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis)

---

_Última atualização: 11/12/2025_
