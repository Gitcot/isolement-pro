@echo off
REM ═══════════════════════════════════════════════════════════════
REM  ISOLEMENT PRO - Script d'installation GitHub
REM ═══════════════════════════════════════════════════════════════

echo.
echo 🚀 ISOLEMENT PRO - Configuration GitHub
echo.
echo ═══════════════════════════════════════════════════════════════
echo.

REM Étape 1 : Initialiser Git
echo [1/5] Initialisation du repository Git...
git init
echo ✓ Repository Git initialisé
echo.

REM Étape 2 : Configurer Git
echo [2/5] Configuration de Git (local)...
git config user.email "votre.email@example.com"
git config user.name "Votre Nom"
echo ✓ Configuration Git locale complétée
echo.

REM Étape 3 : Ajouter tous les fichiers
echo [3/5] Ajout des fichiers au stage...
git add .
echo ✓ Fichiers ajoutés
echo.

REM Étape 4 : Premier commit
echo [4/5] Création du premier commit...
git commit -m "feat: Initial commit - Isolement Pro v1.0

- Application Streamlit complète pour maintenance prédictive
- Gestion d'équipements avec codes QR
- Mesures d'isolement, vibrations et signature électrique
- Module de commissioning/baseline
- Export multi-format (CSV, Excel)
- Architecture SQLAlchemy + SQLite"
echo ✓ Premier commit créé
echo.

REM Étape 5 : Afficher les instructions suivantes
echo [5/5] Affichage des prochaines étapes...
echo.
echo ═══════════════════════════════════════════════════════════════
echo ✅ PROCHAINES ÉTAPES :
echo ═══════════════════════════════════════════════════════════════
echo.
echo 1. Créer un repository GitHub :
echo    - Visitez : https://github.com/new
echo    - Name: isolement-pro
echo    - Description: Suite de Maintenance Prédictive
echo    - Cliquez: Create repository
echo.
echo 2. Ajouter le remote GitHub :
echo    Remplacez VOTRE_USERNAME dans la commande :
echo.
echo    git remote add origin https://github.com/VOTRE_USERNAME/isolement-pro.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Vérifier :
echo    Allez sur https://github.com/VOTRE_USERNAME/isolement-pro
echo.
echo ═══════════════════════════════════════════════════════════════
echo.
pause
