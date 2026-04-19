"""
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║          ISOLEMENT PRO - Suite de Maintenance Prédictive      ║
║                                                               ║
║  📌 Pour lancer l'application, exécutez:                      ║
║                                                               ║
║     streamlit run app.py                                      ║
║                                                               ║
║  📂 Architecture :                                            ║
║     • app.py        → Interface Streamlit complète            ║
║     • database.py   → Modèles SQLAlchemy                      ║
║     • requirements.txt → Dépendances Python                   ║
║     • README.md     → Documentation complète                  ║
║                                                               ║
║  ✅ Fonctionnalités :                                         ║
║     • Gestion d'équipements avec codes QR                     ║
║     • Mesures d'isolement (Terre, Entre-phases, Résistances) ║
║     • Mesures de vibrations (ISO 10816)                       ║
║     • Signature électrique                                    ║
║     • Mise en service (Commissioning/Baseline)                ║
║     • Tableau de bord avec KPIs                               ║
║     • Export multi-format (CSV, Excel)                        ║
║                                                               ║
║  🗄️ Base de données : SQLAlchemy + SQLite                     ║
║  🎨 Interface : Streamlit (Responsive)                        ║
║  📊 Visualisations : Plotly                                   ║
║  🏷️ Codes QR : python-qrcode                                  ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
"""

import sys
from pathlib import Path

# Cette application a été complètement refactorisée.
# Voir app.py pour le code principal.
# Voir database.py pour le modèle de données.
# Voir README.md pour la documentation complète.

if __name__ == "__main__":
    print(__doc__)
    print("\n⚠️ Veuillez lancer: streamlit run app.py\n")