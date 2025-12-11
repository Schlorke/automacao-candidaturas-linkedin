# 📦 Estrutura de Requirements em Projetos Python

## ✅ Sim, é MUITO comum ter `requirements.txt` na raiz!

Ter arquivos `requirements.txt` e `requirements-dev.txt` na raiz do projeto é uma **prática padrão** e amplamente aceita na comunidade Python.

---

## 📊 Padrões Comuns

### 1. **Abordagem Tradicional** (Mais Comum) ⭐

```
projeto/
├── requirements.txt        # Dependências principais (produção)
├── requirements-dev.txt    # Dependências de desenvolvimento
└── README.md
```

**Exemplos de projetos que usam:**

- Django
- Flask
- Requests
- Pandas
- Scrapy

### 2. **Abordagem com Subpastas** (Menos comum)

```
projeto/
├── requirements/
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
└── README.md
```

**Usado por:**

- Projetos muito grandes
- Projetos com múltiplos ambientes (dev, staging, prod)

### 3. **Abordagem Moderna** (Crescendo)

```
projeto/
├── pyproject.toml         # Poetry ou PEP 621
├── poetry.lock            # Se usar Poetry
└── README.md
```

**Usado por:**

- Projetos modernos
- FastAPI
- Projetos que usam Poetry

---

## 🎯 Por que na Raiz?

### Vantagens:

1. **Convenção Padrão**
   - Todos os desenvolvedores Python esperam encontrar na raiz
   - Facilita onboarding de novos desenvolvedores

2. **Simplicidade**
   - Comando direto: `pip install -r requirements.txt`
   - Sem precisar navegar por pastas

3. **Compatibilidade**
   - Funciona com qualquer ferramenta (pip, pipenv, poetry)
   - IDEs reconhecem automaticamente

4. **CI/CD**
   - Ferramentas de CI esperam na raiz
   - GitHub Actions, GitLab CI, etc. funcionam out-of-the-box

---

## 📋 Estrutura Recomendada

### `requirements.txt` (Produção)

```txt
# Dependências principais do projeto
selenium>=4.15.0
webdriver-manager>=4.0.0
PyPDF2>=3.0.0
pdfplumber>=0.10.0
```

**O que incluir:**

- ✅ Bibliotecas necessárias para o projeto rodar
- ✅ Apenas o essencial para produção
- ✅ Versões específicas ou ranges (>=, ==)

### `requirements-dev.txt` (Desenvolvimento)

```txt
# Inclui dependências principais
-r requirements.txt

# Ferramentas de desenvolvimento
ruff>=0.1.0
black>=23.0.0
pytest>=7.4.0
pytest-cov>=4.1.0
```

**O que incluir:**

- ✅ Tudo de `requirements.txt` (via `-r requirements.txt`)
- ✅ Ferramentas de linting/formatting
- ✅ Ferramentas de teste
- ✅ Ferramentas de build
- ✅ Qualquer coisa que não seja necessária em produção

---

## 🔍 Exemplos de Projetos Reais

### Django

```
django/
├── requirements.txt
├── requirements-dev.txt
└── setup.py
```

### Flask

```
flask/
├── requirements.txt
├── requirements-dev.txt
└── setup.py
```

### Requests

```
requests/
├── requirements.txt
├── requirements-dev.txt
└── setup.py
```

### FastAPI (usa Poetry, mas também tem requirements)

```
fastapi/
├── pyproject.toml
├── requirements.txt  # Gerado do Poetry
└── README.md
```

---

## 🆚 Comparação com Outras Abordagens

### Poetry (`pyproject.toml`)

**Vantagens:**

- ✅ Mais moderno
- ✅ Gerenciamento de versões automático
- ✅ Resolve dependências automaticamente

**Desvantagens:**

- ❌ Requer instalação adicional
- ❌ Menos universal (não todos conhecem)

### Pipenv (`Pipfile`)

**Vantagens:**

- ✅ Ambiente virtual integrado
- ✅ Lock file automático

**Desvantagens:**

- ❌ Menos popular que Poetry
- ❌ Requer instalação adicional

### `requirements.txt` (Tradicional)

**Vantagens:**

- ✅ Universal (todos conhecem)
- ✅ Funciona com pip padrão
- ✅ Sem dependências extras
- ✅ Simples e direto

**Desvantagens:**

- ❌ Não resolve dependências automaticamente
- ❌ Precisa gerenciar versões manualmente

---

## 💡 Boas Práticas

### 1. **Sempre use versões**

```txt
# ❌ Ruim
selenium
requests

# ✅ Bom
selenium>=4.15.0
requests>=2.31.0
```

### 2. **Separe produção de desenvolvimento**

```txt
# requirements.txt - Apenas produção
selenium>=4.15.0

# requirements-dev.txt - Inclui dev
-r requirements.txt
pytest>=7.4.0
```

### 3. **Use `-r` para incluir outros arquivos**

```txt
# requirements-dev.txt
-r requirements.txt
ruff>=0.1.0
black>=23.0.0
```

### 4. **Documente dependências opcionais**

```txt
# requirements.txt
selenium>=4.15.0

# requirements-dev.txt
-r requirements.txt
# Opcional: Para processamento de PDF
PyPDF2>=3.0.0  # Opcional
```

### 5. **Mantenha atualizado**

```bash
# Gerar requirements.txt do ambiente atual
pip freeze > requirements.txt

# Ou melhor: use pip-tools
pip-compile requirements.in
```

---

## 🎯 Conclusão

**Sua estrutura atual está PERFEITA!** ✅

```
projeto/
├── requirements.txt        # ✅ Padrão
├── requirements-dev.txt    # ✅ Padrão
├── pyproject.toml         # ✅ Moderno (configuração)
└── setup.py               # ✅ Padrão
```

Esta é exatamente a estrutura que a maioria dos projetos Python usa. Você está seguindo as melhores práticas da indústria!

---

## 📚 Referências

- [PEP 508](https://peps.python.org/pep-0508/) - Dependency specification
- [Python Packaging User Guide](https://packaging.python.org/)
- [pip documentation](https://pip.pypa.io/)
