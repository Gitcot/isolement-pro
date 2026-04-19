# 🔧 Isolement Pro - Suite de Maintenance Prédictive

**Une application complète pour la gestion centralisée de la santé des actifs tournants** (Moteurs, Compresseurs, Pompes)

---

## 📋 Vue d'ensemble

**Isolement Pro** est une suite logicielle dédiée au suivi prédictif de :
- ✅ **Isolement électrique** (Terre, Entre-phases, Résistances ohmiques) selon IEEE 43
- ✅ **Vibrations** (Vitesse RMS, Accélération, Peak) selon ISO 10816
- ✅ **Signature électrique** (Courants, Tensions, Déséquilibres)
- ✅ **Baseline & Commissioning** pour établir les valeurs de référence
- ✅ **Codes QR** pour identification rapide et scan terrain

---

## 🚀 Installation

### Prérequis
- Python 3.10+
- Windows/Linux/macOS

### Étapes

1. **Cloner/Télécharger le projet**
   ```bash
   cd c:\Users\HP\isolement_pro
   ```

2. **Créer un environnement virtuel** (recommandé)
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   source .venv/bin/activate # Linux/macOS
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Lancer l'application**
   ```bash
   streamlit run app.py
   ```

5. **Accéder à l'interface**
   ```
   L'application s'ouvre automatiquement sur http://localhost:8501
   ```

---

## 📁 Structure du Projet

```
isolement_pro/
├── app.py                      # Application Streamlit principale
├── database.py                 # Modèles SQLAlchemy
├── requirements.txt            # Dépendances Python
├── isolement_pro.db           # Base de données SQLite (créée automatiquement)
└── README.md                   # Ce fichier
```

---

## 🎯 Fonctionnalités Principales

### 📊 Tableau de Bord
- Vue générale avec KPIs (Équipements, Mesures, Alertes)
- Dernières mesures par type (Isolement, Vibrations, Signature)
- Indicateurs de santé globale

### 🏭 Parc Équipements
- **Enregistrement** d'équipements avec :
  - Tag/Identifiant unique
  - Atelier de rattachement
  - Caractéristiques nominales (Puissance, Courant, Vitesse, Roulements)
- **Génération automatique** de QR Codes
- **Téléchargement** des QR Codes pour impression

### 🔧 Mise en Service (Commissioning)
- Établissement des valeurs **Baseline** pour chaque équipement
- Vibration de référence (mm/s RMS)
- Courant de référence (A)
- Isolement de référence (MΩ)
- Ces données servent de comparaison pour détecter les dégradations

### 📈 Mesures d'Isolement
- **Enregistrement** :
  - Résistance Terre (L1, L2, L3) en MΩ
  - Résistance Entre-phases (L12, L23, L31) en MΩ
  - Résistances ohmiques (U, V, W) en Ω
- **Alertes automatiques** :
  - 🔴 **CRITIQUE** si Terre < 2 MΩ (IEEE 43)
  - 🟠 **ALERTE** si Terre < 50 MΩ
  - 🟠 **Déséquilibre ohmique** si (Max-Min)/Moyenne > 5%
- **Historique** et **graphiques de tendance**

### 📉 Mesures de Vibrations
- **Enregistrement** :
  - Vitesse RMS (mm/s) - paramètre principal
  - Accélération (g)
  - Peak (g) - diagnostic avancé
  - Point de mesure (Accouplement / Opposé)
- **Alertes automatiques (ISO 10816)** :
  - 🟢 **OK** si Vitesse ≤ 2.8 mm/s
  - 🟠 **ALERTE** si 2.8 < Vitesse ≤ 4.5 mm/s
  - 🔴 **DANGER** si Vitesse > 4.5 mm/s
- **Enregistrement comme Baseline**
- **Historique et tendances**

### ⚡ Signature Électrique
- **Enregistrement** :
  - Courant à vide et en charge (A)
  - Tensions L1, L2, L3 (V)
- **Calcul automatique** du déséquilibre courant (%)
- **Alerte** si déséquilibre > 5%
- **Historique complet**

### 📂 Export & Historique
- **Export global** pour chaque type de mesure (CSV)
- **Export par équipement** en Excel multi-feuilles :
  - Isolement
  - Vibrations
  - Signature Électrique
  - Un clic pour tout télécharger

---

## 🗄️ Architecture Base de Données

### Tables

#### **equipements**
| Colonne | Type | Description |
|---------|------|-------------|
| id | INT PK | Clé primaire |
| tag | STR UNIQUE | Identifiant unique |
| atelier | STR | Atelier de rattachement |
| puissance_kw | FLOAT | Puissance en kW |
| courant_nominal_a | FLOAT | Courant nominal en A |
| vitesse_rpm | FLOAT | Vitesse en tr/min |
| type_roulements | STR | Type de roulements (SKF, FAG, etc.) |
| qr_code | BLOB | QR Code encodé en binary |
| date_creation | DATETIME | Date de création |
| date_mise_en_service | DATETIME | Date de mise en service |

#### **mesures_isolement**
| Colonne | Type | Description |
|---------|------|-------------|
| id | INT PK | Clé primaire |
| equipement_id | INT FK | Référence équipement |
| date_mesure | DATETIME | Date/heure de la mesure |
| terre_l1/l2/l3_mohm | FLOAT | Résistance Terre en MΩ |
| entraphases_l12/l23/l31_mohm | FLOAT | Résistance Entre-phases en MΩ |
| resistance_u/v/w_ohm | FLOAT | Résistances ohmiques en Ω |
| alerte_isolement | BOOL | Alerte si < 2 MΩ |
| alerte_ohm | BOOL | Alerte si déséquilibre > 5% |
| commentaire | TEXT | Observations |

#### **mesures_vibrations**
| Colonne | Type | Description |
|---------|------|-------------|
| id | INT PK | Clé primaire |
| equipement_id | INT FK | Référence équipement |
| date_mesure | DATETIME | Date/heure de la mesure |
| point_mesure | STR | Côté Accouplement ou Opposé |
| vitesse_rms_mms | FLOAT | Vitesse RMS en mm/s |
| acceleration_g | FLOAT | Accélération en g |
| peak_g | FLOAT | Peak en g |
| alerte_vibrations | BOOL | Alerte si > 2.8 mm/s |
| danger_vibrations | BOOL | Danger si > 4.5 mm/s |
| is_baseline | BOOL | Marquage comme référence |
| commentaire | TEXT | Observations |

#### **signature_electrique**
| Colonne | Type | Description |
|---------|------|-------------|
| id | INT PK | Clé primaire |
| equipement_id | INT FK | Référence équipement |
| date_mesure | DATETIME | Date/heure de la mesure |
| courant_vide_a | FLOAT | Courant à vide en A |
| courant_charge_a | FLOAT | Courant en charge en A |
| tension_l1/l2/l3_v | FLOAT | Tensions en V |
| desequilibre_courant_pct | FLOAT | Déséquilibre en % |
| alerte_desequilibre | BOOL | Alerte si > 5% |
| commentaire | TEXT | Observations |

#### **commissioning_records**
| Colonne | Type | Description |
|---------|------|-------------|
| id | INT PK | Clé primaire |
| equipement_id | INT FK UNIQUE | Référence équipement (une seule par équipement) |
| date_commissioning | DATETIME | Date de mise en service |
| vibration_baseline_mms | FLOAT | Vibration de référence |
| courant_baseline_a | FLOAT | Courant de référence |
| isolement_baseline_mohm | FLOAT | Isolement de référence |
| commentaire | TEXT | Observations |

---

## 📊 Normes & Seuils d'Alerte

### Isolement Électrique (IEEE 43)
```
🟢 OK           : Isolement ≥ 50 MΩ
🟠 ALERTE       : 2 MΩ ≤ Isolement < 50 MΩ
🔴 CRITIQUE     : Isolement < 2 MΩ
```

### Vibrations (ISO 10816)
```
🟢 OK           : Vitesse RMS ≤ 2.8 mm/s
🟠 ALERTE       : 2.8 < Vitesse RMS ≤ 4.5 mm/s
🔴 DANGER       : Vitesse RMS > 4.5 mm/s
```

### Déséquilibre Ohmique
```
🟢 OK           : Déséquilibre ≤ 5%
🟠 ALERTE       : Déséquilibre > 5%
```

---

## 🔒 Garanties & Sécurité

✅ **Pas de doublons** : Un tag ne peut être utilisé qu'une fois  
✅ **Historique trié** : Les mesures sont triées par date décroissante (récentes en premier)  
✅ **Cascade suppression** : Supprimer un équipement supprime ses mesures  
✅ **Validation des données** : Les champs numériques acceptent uniquement des chiffres  
✅ **SQLAlchemy ORM** : Protection contre les injections SQL  

---

## 💡 Utilisation Recommandée

### Flux Typique

1. **Créer un équipement** → Générer QR Code → Imprimer l'étiquette
2. **Effectuer le Commissioning** → Établir les Baselines
3. **Saisir les mesures régulières** (quotidien/hebdo/mensuel)
4. **Consulter le tableau de bord** pour détecter les anomalies
5. **Exporter l'historique** pour traçabilité/audits

---

## 🆘 Dépannage

### L'application ne démarre pas
```bash
# Vérifier l'installation
pip install -r requirements.txt

# Vérifier la version de Python
python --version  # Doit être 3.10+
```

### Erreur "ModuleNotFoundError"
```bash
# Réactiver l'environnement virtuel
.venv\Scripts\activate   # Windows
source .venv/bin/activate # Linux/macOS
```

### Base de données corrompue
```bash
# Supprimer et régénérer
rm isolement_pro.db  # ou delete isolement_pro.db sur Windows
# Relancer l'app pour recréer
```

---

## 📞 Support

Pour toute question ou amélioration, consultez la documentation Streamlit et SQLAlchemy.

---

## 📄 Licence

Confidentiel - Propriété Industrielle
