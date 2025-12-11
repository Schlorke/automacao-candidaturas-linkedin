# 🚀 Comandos Rápidos - Python (com pnpm)

## 📋 Comparação: TypeScript vs Python

| TypeScript       | Python            | O que faz                     |
| ---------------- | ----------------- | ----------------------------- |
| `pnpm lint`      | `pnpm lint`       | Verifica erros no código      |
| `pnpm lint:fix`  | `pnpm lint:fix`   | Corrige erros automaticamente |
| `pnpm format`    | `pnpm format`     | Formata código Python         |
| `pnpm format:md` | `pnpm format:md`  | Formata arquivos Markdown     |
| -                | `pnpm format:all` | Formata Python + Markdown     |
| -                | `pnpm check:all`  | Verifica tudo (lint + format) |

## 🐍 Comandos Python

### Linting (verificar erros)

```bash
# Verificar erros
pnpm lint

# Corrigir erros automaticamente
pnpm lint:fix
```

### Formatação

```bash
# Formatar código Python
pnpm format

# Verificar formatação sem alterar
pnpm format:check

# Formatar apenas Markdown
pnpm format:md

# Formatar tudo (Python + Markdown)
pnpm format:all

# Verificar tudo sem alterar
pnpm check:all
```

## 🔧 Comandos Diretos (sem npm)

Se preferir usar diretamente:

```bash
# Linting
python -m ruff check .              # Verificar
python -m ruff check --fix .         # Corrigir

# Formatação Python
python -m black .                    # Formatar
python -m black --check .            # Verificar

# Formatação Markdown
npx prettier --write "**/*.md"      # Formatar
npx prettier --check "**/*.md"     # Verificar
```

## 📚 Ferramentas Python vs TypeScript

### TypeScript/JavaScript

- **ESLint** → Linter
- **Prettier** → Formatador
- **TypeScript Compiler** → Verificação de tipos

### Python

- **Ruff** → Linter (equivalente ao ESLint)
- **Black** → Formatador (equivalente ao Prettier)
- **mypy** → Verificação de tipos (equivalente ao TypeScript)

## 💡 Dica

Use `pnpm` exatamente como você já conhece do TypeScript!

```bash
# Workflow típico antes de commitar
pnpm lint:fix      # Corrige erros
pnpm format:all    # Formata tudo
pnpm check:all     # Verifica se está tudo OK
```

## 📦 Instalação

Se ainda não tiver o Prettier instalado:

```bash
pnpm install
```
