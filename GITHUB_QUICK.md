# 🚀 ISOLEMENT PRO - Commandes Rapides pour GitHub

## ⚡ Copier-Coller (3 minutes)

### ÉTAPE 1 : Configuration initiale (une seule fois)
```powershell
git init
git config user.email "cotol91@gmail.com"
git config user.name "Gitcot"
```

### ÉTAPE 2 : Premier commit
```powershell
git add .
git commit -m "feat: Initial commit - Isolement Pro v1.0"
```

### ÉTAPE 3 : Créer le repository sur GitHub
1. Visitez : https://github.com/new
2. Name: `isolement-pro`
3. Description: `Suite de Maintenance Prédictive`
4. Visibility: `Public`
5. License: `MIT License`
6. Cliquez: `Create repository`

### ÉTAPE 4 : Ajouter le remote et pousser
```powershell
git branch -M main
git remote add origin https://github.com/Gitcot/isolement-pro.git
git push -u origin main
```

**Remplacez :** `VOTRE_USERNAME` par votre nom d'utilisateur GitHub

---

## 📋 Checkliste

- [ ] Git installé et configuré
- [ ] Premier commit créé
- [ ] Repository créé sur GitHub.com
- [ ] Remote ajouté
- [ ] Code poussé sur GitHub
- [ ] Repository vérifié sur GitHub.com

---

## 🔄 Après : Commandes quotidiennes

```powershell
# Voir le statut
git status

# Ajouter et committer
git add .
git commit -m "fix: Correct bug X"

# Pousser
git push origin main

# Voir l'historique
git log --oneline
```

---

## 🆘 Aide rapide

### Erreur : "Username not found"
→ Utilisez un **token d'accès personnel** : https://github.com/settings/tokens

### Erreur : "remote already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/VOTRE_USERNAME/isolement-pro.git
```

### Voir les fichiers stagés
```powershell
git status
```

---

## 📚 Documentation
- Guide complet: Voir `GITHUB_SETUP.md`
- Script interactif: Exécuter `setup-github.ps1`
- Commandes batch: Exécuter `setup-github.bat`
