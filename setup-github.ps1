# Script PowerShell para configurar repositório no GitHub
# Execute: .\setup-github.ps1

$REPO_NAME = "automacao-candidaturas-linkedin"
$GITHUB_USER = "Schlorke"

Write-Host "🚀 Configurando repositório no GitHub..." -ForegroundColor Cyan
Write-Host ""

# Verificar se já existe remote
try {
    $currentUrl = git remote get-url origin 2>$null
    if ($currentUrl) {
        Write-Host "⚠️  Remote 'origin' já configurado!" -ForegroundColor Yellow
        Write-Host "URL atual: $currentUrl"
        $response = Read-Host "Deseja atualizar? (s/n)"
        if ($response -eq "s" -or $response -eq "S") {
            git remote set-url origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
            Write-Host "✅ Remote atualizado!" -ForegroundColor Green
        }
    }
} catch {
    Write-Host "📦 Adicionando remote origin..." -ForegroundColor Cyan
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
    Write-Host "✅ Remote configurado!" -ForegroundColor Green
}

Write-Host ""
Write-Host "📋 PRÓXIMOS PASSOS:" -ForegroundColor Yellow
Write-Host "1. Crie o repositório no GitHub: https://github.com/new" -ForegroundColor White
Write-Host "   Nome: $REPO_NAME" -ForegroundColor Gray
Write-Host "   Descrição: Sistema inteligente para análise e automação de candidaturas em vagas remotas no LinkedIn" -ForegroundColor Gray
Write-Host "   Visibilidade: Público ou Privado (sua escolha)" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Após criar, execute:" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor Cyan
Write-Host ""
Write-Host "Ou se a branch for 'master':" -ForegroundColor Gray
Write-Host "   git push -u origin master" -ForegroundColor Cyan

