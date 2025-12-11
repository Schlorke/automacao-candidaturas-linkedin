# 🛠️ Guia de Linters e Formatadores

Este projeto está configurado com ferramentas de linting e formatação para manter a qualidade do código.

## 📦 Ferramentas Instaladas

### Python

- **Ruff**: Linter Python moderno e rápido
- **Black**: Formatador automático de código Python

### Markdown e outros

- **Prettier**: Formatador para Markdown, JSON, YAML, etc.

## 🚀 Como Usar

### ⚡ Comandos Rápidos (recomendado)

```bash
# Linting
pnpm lint          # Verificar erros
pnpm lint:fix      # Corrigir erros automaticamente

# Formatação
pnpm format        # Formatar código Python
pnpm format:check  # Verificar formatação Python
pnpm format:md     # Formatar Markdown/JSON/YAML
pnpm format:all   # Formatar tudo (Python + Markdown)

# Verificar tudo
pnpm check:all     # Lint + format check
```

### Python - Linting com Ruff

```bash
# Via pnpm (recomendado)
pnpm lint          # Verificar problemas
pnpm lint:fix      # Corrigir automaticamente

# Comando direto
python -m ruff check .
python -m ruff check --fix .

# Verificar um arquivo específico
python -m ruff check automacao_com_visao_computacional.py
```

### Python - Formatação com Black

```bash
# Via pnpm (recomendado)
pnpm format        # Formatar tudo
pnpm format:check  # Verificar sem alterar

# Comando direto
python -m black .
python -m black --check .

# Formatar um arquivo específico
python -m black automacao_com_visao_computacional.py
```

### Markdown - Formatação com Prettier

```bash
# Via pnpm (recomendado)
pnpm format:md     # Formatar Markdown/JSON/YAML
pnpm format:md:check  # Verificar sem alterar

# Comando direto
npx prettier --write "**/*.{md,json,yml,yaml}"
npx prettier --check "**/*.{md,json,yml,yaml}"

# Formatar arquivo específico
npx prettier --write README.md
```

## ⚙️ Configurações

### Ruff (`pyproject.toml`)

- Linha máxima: 100 caracteres
- Python 3.11+
- Regras: pycodestyle, pyflakes, isort, flake8-bugbear

### Black (`pyproject.toml`)

- Linha máxima: 100 caracteres
- Compatível com Python 3.11+

### Prettier (`.prettierrc`)

- Markdown: largura de linha 100, preserva quebras
- JSON/YAML: largura padrão 80
- Fim de linha: LF (Unix)

## 📝 Arquivos Ignorados

- `.prettierignore`: Ignora PDFs, logs, e arquivos gerados
- Black ignora automaticamente: `.venv`, `node_modules`, etc.

## 🔧 Integração com Editores

### VS Code / Cursor

Instale as extensões:

- **Ruff** (astral-sh.ruff)
- **Black Formatter** (ms-python.black-formatter)
- **Prettier** (esbenp.prettier-vscode)

As extensões formatarão automaticamente ao salvar (se configurado).

## 📚 Comandos Úteis

```bash
# Workflow completo antes de commitar
pnpm lint:fix      # Corrige erros
pnpm format:all   # Formata tudo
pnpm check:all    # Verifica se está tudo OK

# Comandos diretos (alternativa)
python -m ruff check --fix . && python -m black . && pnpm format:md
```
