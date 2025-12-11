# Contribuindo

## Desenvolvimento

### Configuração do Ambiente

1. Clone o repositório
2. Crie um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # ou
   venv\Scripts\activate  # Windows
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements-dev.txt
   ```

### Comandos de Desenvolvimento

Use `tasks.py` para comandos comuns:

```bash
# Verificar código
python tasks.py lint
python tasks.py format-check

# Corrigir automaticamente
python tasks.py lint-fix
python tasks.py format

# Verificar tudo
python tasks.py check-all
```

### Padrões de Código

- Use `black` para formatação (linha máxima: 100 caracteres)
- Use `ruff` para linting
- Siga PEP 8 (com adaptações do black)
- Use type hints quando possível

### Estrutura do Projeto

```
.
├── src/              # Código fonte
├── tests/            # Testes (quando adicionados)
├── docs/             # Documentação
├── data/             # Dados gerados
├── assets/           # Arquivos estáticos
├── tasks.py          # Scripts de desenvolvimento
├── requirements.txt  # Dependências principais
└── requirements-dev.txt  # Dependências de desenvolvimento
```
