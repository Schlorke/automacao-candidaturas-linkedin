.PHONY: help lint lint-fix format format-check format-md format-all check-all install-dev

help: ## Mostra esta mensagem de ajuda
	@echo "Comandos disponíveis:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install-dev: ## Instala dependências de desenvolvimento
	pip install ruff black
	pnpm install

lint: ## Verifica erros de linting
	python -m ruff check .

lint-fix: ## Corrige erros de linting automaticamente
	python -m ruff check --fix .

format: ## Formata código Python
	python -m black .

format-check: ## Verifica formatação sem alterar
	python -m black --check .

format-md: ## Formata arquivos Markdown/JSON/YAML
	pnpm format:md

format-all: format format-md ## Formata tudo (Python + Markdown)

check-all: lint format-check format-md:check ## Verifica tudo (lint + format)

format-md:check: ## Verifica formatação Markdown sem alterar
	pnpm format:md:check


