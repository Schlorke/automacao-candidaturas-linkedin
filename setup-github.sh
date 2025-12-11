#!/bin/bash
# Script para configurar repositório no GitHub
# Execute: bash setup-github.sh

REPO_NAME="automacao-candidaturas-linkedin"
GITHUB_USER="Schlorke"

echo "🚀 Configurando repositório no GitHub..."
echo ""

# Verificar se já existe remote
if git remote get-url origin 2>/dev/null; then
    echo "⚠️  Remote 'origin' já configurado!"
    echo "URL atual: $(git remote get-url origin)"
    read -p "Deseja atualizar? (s/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Ss]$ ]]; then
        git remote set-url origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
    fi
else
    echo "📦 Adicionando remote origin..."
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
fi

echo ""
echo "✅ Remote configurado!"
echo ""
echo "📋 PRÓXIMOS PASSOS:"
echo "1. Crie o repositório no GitHub: https://github.com/new"
echo "   Nome: $REPO_NAME"
echo "   Descrição: Sistema inteligente para análise e automação de candidaturas em vagas remotas no LinkedIn"
echo "   Visibilidade: Público ou Privado (sua escolha)"
echo ""
echo "2. Após criar, execute:"
echo "   git push -u origin main"
echo ""
echo "Ou se a branch for 'master':"
echo "   git push -u origin master"

