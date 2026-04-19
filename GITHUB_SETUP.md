# 📚 Guide Complet : Publier Isolement Pro sur GitHub

## 🎯 Objectif
Créer un repository GitHub public pour partager votre application Isolement Pro.

---

## 📋 Table des Matières
1. [Prérequis](#prérequis)
2. [Étape 1 : Créer le Repository GitHub](#étape-1--créer-le-repository-github)
3. [Étape 2 : Initialiser Git Localement](#étape-2--initialiser-git-localement)
4. [Étape 3 : Premier Commit](#étape-3--premier-commit)
5. [Étape 4 : Ajouter le Remote](#étape-4--ajouter-le-remote)
6. [Étape 5 : Pousser sur GitHub](#étape-5--pousser-sur-github)
7. [Vérification Finale](#vérification-finale)
8. [Commandes Git Utiles](#commandes-git-utiles)

---

## 🔍 Prérequis

✓ Un compte GitHub (créez-en un sur [github.com](https://github.com))  
✓ Git installé (`git --version` pour vérifier)  
✓ Les fichiers du projet dans `c:\Users\HP\isolement_pro\`

---

## Étape 1 : Créer le Repository GitHub

### 1.1 Accéder à GitHub
- Visitez : **https://github.com/new**
- Connectez-vous à votre compte GitHub

### 1.2 Remplir le formulaire

| Champ | Valeur |
|-------|--------|
| **Repository name** | `isolement-pro` |
| **Description** | `Suite de Maintenance Prédictive - Gestion centralisée de la santé des actifs tournants` |
| **Visibility** | `Public` (pour partager) ou `Private` (privé) |
| **Add a README file** | ❌ Non (on en a déjà un) |
| **Add .gitignore** | ❌ Non (on en a déjà un) |
| **Choose a license** | `MIT License` (recommandé) |

### 1.3 Cliquer sur "Create repository"

✅ Vous recevrez une URL comme : 
```
https://github.com/VOTRE_USERNAME/isolement-pro.git
```

**Notez cette URL, vous en aurez besoin à l'Étape 4**

---

## Étape 2 : Initialiser Git Localement

Ouvrez **PowerShell** ou **Git Bash** et naviguez vers le dossier du projet :

```powershell
cd c:\Users\HP\isolement_pro
```

Puis initialisez Git :

```powershell
git init
```

**Résultat attendu :**
```
Initialized empty Git repository in C:\Users\HP\isolement_pro\.git\
```

---

## Étape 3 : Premier Commit

### 3.1 Configurer Git (une seule fois)

```powershell
git config user.email "votre.email@gmail.com"
git config user.name "Votre Nom"
```

**Remplacez :**
- `votre.email@gmail.com` → Votre adresse email
- `Votre Nom` → Votre nom d'utilisateur

### 3.2 Ajouter tous les fichiers au stage

```powershell
git add .
```

**Vérifier :**
```powershell
git status
```

**Résultat attendu :**
```
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   README.md
        new file:   app.py
        new file:   database.py
        ...
```

### 3.3 Créer le premier commit

```powershell
git commit -m "feat: Initial commit - Isolement Pro v1.0

- Application Streamlit complète pour maintenance prédictive
- Gestion d'équipements avec codes QR
- Mesures d'isolement, vibrations et signature électrique
- Module de commissioning/baseline
- Export multi-format (CSV, Excel)
- Architecture SQLAlchemy + SQLite"
```

**Résultat attendu :**
```
[master (root-commit) a1b2c3d] feat: Initial commit - Isolement Pro v1.0
 8 files changed, 1200 insertions(+)
 ...
```

---

## Étape 4 : Ajouter le Remote

Le "remote" est la référence à votre repository GitHub distant.

```powershell
git remote add origin https://github.com/VOTRE_USERNAME/isolement-pro.git
```

**Remplacez :** `VOTRE_USERNAME` → Votre nom d'utilisateur GitHub

### Vérifier le remote :
```powershell
git remote -v
```

**Résultat attendu :**
```
origin  https://github.com/VOTRE_USERNAME/isolement-pro.git (fetch)
origin  https://github.com/VOTRE_USERNAME/isolement-pro.git (push)
```

---

## Étape 5 : Pousser sur GitHub

Avant de pousser, renommez la branche en `main` (convention GitHub) :

```powershell
git branch -M main
```

Puis poussez votre code :

```powershell
git push -u origin main
```

**Première fois :** GitHub vous demandra de vous authentifier
- Utilisez votre **token d'accès personnel** (voir section Dépannage)

---

## ✅ Vérification Finale

### Vérifier sur GitHub

1. Visitez : **https://github.com/VOTRE_USERNAME/isolement-pro**
2. Vous devez voir :
   - ✓ Tous vos fichiers listés
   - ✓ Le `README.md` affiché
   - ✓ L'historique des commits

### Vérifier localement

```powershell
git log --oneline
```

**Résultat :**
```
a1b2c3d (HEAD -> main, origin/main) feat: Initial commit - Isolement Pro v1.0
```

---

## 🔧 Commandes Git Utiles

### Voir le statut
```powershell
git status
```

### Voir l'historique
```powershell
git log --oneline
git log --graph --all --decorate
```

### Faire un nouveau commit
```powershell
git add .
git commit -m "Description du changement"
git push origin main
```

### Cloner le repository
```powershell
git clone https://github.com/VOTRE_USERNAME/isolement-pro.git
```

### Voir les modifications
```powershell
git diff
```

---

## 🆘 Dépannage

### ❌ "fatal: could not read Username"

**Solution :** Créer un token d'accès personnel

1. Allez sur : **https://github.com/settings/tokens**
2. Cliquez : "Generate new token"
3. Sélectionnez les scopes : `repo`, `gist`
4. Copiez le token
5. À la demande du password, collez le token

### ❌ "fatal: remote origin already exists"

**Solution :**
```powershell
git remote remove origin
git remote add origin https://github.com/VOTRE_USERNAME/isolement-pro.git
```

### ❌ "Permission denied (publickey)"

**Solution :** Configurez SSH keys (voir GitHub Docs)
Ou utilisez HTTPS avec un token (recommandé)

---

## 📝 Conventions de Commit

Utilisez ce format pour les commits :

```
<type>: <description courte>

<description longue optionnelle>
```

### Types courants :
- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage
- `refactor:` Restructuration du code
- `test:` Ajout/modification de tests
- `chore:` Tâches de maintenance

### Exemples :
```
feat: Add QR code generation for equipments
fix: Fix border parameter compatibility issue
docs: Update installation instructions
```

---

## 🚀 Prochain Étapes

Après avoir publié sur GitHub :

1. **Ajouter un fichier LICENSE** (MIT déjà sélectionné)
2. **Créer des Issues** pour les bugs/features
3. **Créer des Pull Requests** pour les modifications
4. **Ajouter un CONTRIBUTING.md** si vous acceptez des contributions
5. **Créer des Releases** pour les versions stables

---

## 📚 Ressources Utiles

- [Documentation GitHub](https://docs.github.com)
- [Git Guide Complet](https://git-scm.com/book/fr/v2)
- [GitHub CLI](https://cli.github.com/)
- [Commit Message Guidelines](https://www.conventionalcommits.org/)

---

**✨ Bravo ! Votre projet est maintenant sur GitHub ! ✨**
