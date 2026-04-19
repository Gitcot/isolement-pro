# ═══════════════════════════════════════════════════════════════
# ISOLEMENT PRO - Script d'installation GitHub (PowerShell)
# ═══════════════════════════════════════════════════════════════

Write-Host ""
Write-Host "╔══════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                          ║" -ForegroundColor Cyan
Write-Host "║  🚀 ISOLEMENT PRO - Configuration GitHub Step-by-Step    ║" -ForegroundColor Cyan
Write-Host "║                                                          ║" -ForegroundColor Cyan
Write-Host "╚══════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Vérifier Git
Write-Host "[CHECK] Vérification de Git..." -ForegroundColor Yellow
$gitVersion = git --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ $gitVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Git n'est pas installé !" -ForegroundColor Red
    Write-Host "  Visitez : https://git-scm.com/download/win" -ForegroundColor Yellow
    exit
}
Write-Host ""

# ÉTAPE 1 : Git init
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "[ÉTAPE 1] Initialisation du repository Git..." -ForegroundColor Cyan
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Read-Host "Appuyez sur Entrée pour continuer"

git init
Write-Host "✓ Repository Git initialisé" -ForegroundColor Green
Write-Host ""

# ÉTAPE 2 : Configuration Git
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "[ÉTAPE 2] Configuration de Git..." -ForegroundColor Cyan
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan

$email = Read-Host "Entrez votre email GitHub"
$name = Read-Host "Entrez votre nom (ex: John Doe)"

git config user.email $email
git config user.name $name

Write-Host "✓ Configuration locale complétée" -ForegroundColor Green
Write-Host "  Email: $email" -ForegroundColor Gray
Write-Host "  Nom: $name" -ForegroundColor Gray
Write-Host ""

# ÉTAPE 3 : Git add
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "[ÉTAPE 3] Ajout des fichiers..." -ForegroundColor Cyan
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Read-Host "Appuyez sur Entrée pour continuer"

git add .
Write-Host "✓ Fichiers ajoutés au stage" -ForegroundColor Green

git status
Write-Host ""

# ÉTAPE 4 : Premier commit
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "[ÉTAPE 4] Création du premier commit..." -ForegroundColor Cyan
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Read-Host "Appuyez sur Entrée pour continuer"

$commitMessage = @"
feat: Initial commit - Isolement Pro v1.0

- Application Streamlit complète pour maintenance prédictive
- Gestion d'équipements avec codes QR
- Mesures d'isolement, vibrations et signature électrique
- Module de commissioning/baseline
- Export multi-format (CSV, Excel)
- Architecture SQLAlchemy + SQLite
"@

git commit -m $commitMessage
Write-Host "✓ Premier commit créé" -ForegroundColor Green
Write-Host ""

# ÉTAPE 5 : Configuration GitHub
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "[ÉTAPE 5] Configuration GitHub..." -ForegroundColor Cyan
Write-Host "══════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "ℹ️  Vous devez d'abord créer un repository sur GitHub :" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Visitez : https://github.com/new" -ForegroundColor Cyan
Write-Host "2. Remplissez :" -ForegroundColor Cyan
Write-Host "   - Repository name: isolement-pro" -ForegroundColor White
Write-Host "   - Description: Suite de Maintenance Prédictive" -ForegroundColor White
Write-Host "   - Visibility: Public" -ForegroundColor White
Write-Host "   - Add license: MIT License" -ForegroundColor White
Write-Host "3. Cliquez: Create repository" -ForegroundColor Cyan
Write-Host ""

$username = Read-Host "Entrez votre username GitHub"
$continue = Read-Host "Avez-vous créé le repository ? (oui/non)"

if ($continue -eq "oui") {
    # Renommer la branche
    git branch -M main
    Write-Host "✓ Branche renommée en 'main'" -ForegroundColor Green
    Write-Host ""
    
    # Ajouter le remote
    $remoteUrl = "https://github.com/$username/isolement-pro.git"
    git remote add origin $remoteUrl
    Write-Host "✓ Remote ajouté : $remoteUrl" -ForegroundColor Green
    Write-Host ""
    
    # Pousser
    Write-Host "═══════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "[ÉTAPE 6] Envoi vers GitHub..." -ForegroundColor Cyan
    Write-Host "═══════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "⚠️  GitHub vous demandera votre authentification :" -ForegroundColor Yellow
    Write-Host "   - Username: $username" -ForegroundColor White
    Write-Host "   - Password: Utilisez un token d'accès personnel" -ForegroundColor White
    Write-Host "   - Créer un token: https://github.com/settings/tokens" -ForegroundColor White
    Write-Host ""
    Read-Host "Appuyez sur Entrée pour pousser"
    
    git push -u origin main
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "╔══════════════════════════════════════════════════════════╗" -ForegroundColor Green
        Write-Host "║                                                          ║" -ForegroundColor Green
        Write-Host "║  ✅ SUCCÈS ! Votre projet est sur GitHub !               ║" -ForegroundColor Green
        Write-Host "║                                                          ║" -ForegroundColor Green
        Write-Host "╚══════════════════════════════════════════════════════════╝" -ForegroundColor Green
        Write-Host ""
        Write-Host "📍 Accédez à votre repository :" -ForegroundColor Cyan
        Write-Host "   https://github.com/$username/isolement-pro" -ForegroundColor White
        Write-Host ""
        
        Write-Host "📝 Vérifications :" -ForegroundColor Cyan
        Write-Host "  1. Visitez l'URL ci-dessus" -ForegroundColor White
        Write-Host "  2. Vérifiez que tous les fichiers sont présents" -ForegroundColor White
        Write-Host "  3. Consultez l'onglet 'Commits'" -ForegroundColor White
        Write-Host ""
    } else {
        Write-Host "✗ Erreur lors du push. Vérifiez votre authentification." -ForegroundColor Red
    }
} else {
    Write-Host "⚠️  Veuillez créer le repository sur GitHub d'abord !" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "📚 Prochaines commandes utiles :" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Voir les commits :" -ForegroundColor Yellow
Write-Host "  git log --oneline" -ForegroundColor White
Write-Host ""
Write-Host "Faire un nouveau commit :" -ForegroundColor Yellow
Write-Host "  git add ." -ForegroundColor White
Write-Host "  git commit -m 'Description du changement'" -ForegroundColor White
Write-Host "  git push origin main" -ForegroundColor White
Write-Host ""
Write-Host "Cloner le repository :" -ForegroundColor Yellow
Write-Host "  git clone https://github.com/$username/isolement-pro.git" -ForegroundColor White
Write-Host ""

pause
