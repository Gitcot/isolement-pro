@echo off
REM ═══════════════════════════════════════════════════════════════
REM  ISOLEMENT PRO - Menu de Lancement
REM ═══════════════════════════════════════════════════════════════

cls
echo.
echo ╔═══════════════════════════════════════════════════════════╗
echo ║                                                           ║
echo ║  🚀 ISOLEMENT PRO - GitHub Configuration                 ║
echo ║                                                           ║
echo ║         Choisissez comment configurer GitHub :            ║
echo ║                                                           ║
echo ╚═══════════════════════════════════════════════════════════╝
echo.
echo.
echo   Option 1️⃣  : 📖 Lire le guide visuel
echo               (Fichier: GITHUB_VISUAL.txt)
echo               Temps: 2-3 minutes
echo.
echo   Option 2️⃣  : 📚 Lire la documentation complète
echo               (Fichier: GITHUB_SETUP.md)
echo               Temps: 10-15 minutes
echo.
echo   Option 3️⃣  : ⚡ Copier-coller les commandes
echo               (Fichier: GITHUB_QUICK.md)
echo               Temps: 3-5 minutes
echo.
echo   Option 4️⃣  : 🖥️  Lancer le script PowerShell interactif
echo               (Fichier: setup-github.ps1)
echo               Temps: 10 minutes (entièrement automatisé)
echo.
echo   Option 5️⃣  : 💻 Exécuter le script Batch
echo               (Fichier: setup-github.bat)
echo               Temps: 10 minutes
echo.
echo   Option 6️⃣  : 📋 Résumé de tous les fichiers
echo               (Fichier: README_GITHUB.md)
echo.
echo.
set /p choice="Sélectionnez une option (1-6): "

if "%choice%"=="1" (
    start notepad GITHUB_VISUAL.txt
    echo.
    echo ✓ Fichier ouvert : GITHUB_VISUAL.txt
    echo.
)

if "%choice%"=="2" (
    start notepad GITHUB_SETUP.md
    echo.
    echo ✓ Fichier ouvert : GITHUB_SETUP.md
    echo.
)

if "%choice%"=="3" (
    start notepad GITHUB_QUICK.md
    echo.
    echo ✓ Fichier ouvert : GITHUB_QUICK.md
    echo.
)

if "%choice%"=="4" (
    echo.
    echo 🚀 Lancement du script PowerShell interactif...
    echo.
    powershell -ExecutionPolicy Bypass -File setup-github.ps1
)

if "%choice%"=="5" (
    echo.
    echo 🚀 Lancement du script Batch...
    echo.
    call setup-github.bat
)

if "%choice%"=="6" (
    start notepad README_GITHUB.md
    echo.
    echo ✓ Fichier ouvert : README_GITHUB.md
    echo.
)

echo.
pause
