"""
Modèles SQLAlchemy pour Isolement Pro - Suite de Maintenance Prédictive
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean, LargeBinary
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime
import os

# Configuration de la base de données
DATABASE_URL = "sqlite:///./isolement_pro.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Equipement(Base):
    """Table des équipements (moteurs/compresseurs/pompes)"""
    __tablename__ = "equipements"

    id = Column(Integer, primary_key=True, index=True)
    tag = Column(String(100), unique=True, index=True)  # Identifiant unique
    atelier = Column(String(100), nullable=False)
    puissance_kw = Column(Float)  # Puissance en kW
    courant_nominal_a = Column(Float)  # Courant nominal en A
    vitesse_rpm = Column(Float)  # Vitesse en tr/min
    type_roulements = Column(String(100))  # Type de roulements (SKF, FAG, etc.)
    
    # QR Code
    qr_code = Column(LargeBinary)  # Stockage du QR Code en binary
    
    # Dates
    date_creation = Column(DateTime, default=datetime.utcnow)
    date_mise_en_service = Column(DateTime, nullable=True)
    
    # Relations
    mesures_isolement = relationship("MesureIsolement", back_populates="equipement", cascade="all, delete-orphan")
    mesures_vibrations = relationship("MesureVibrations", back_populates="equipement", cascade="all, delete-orphan")
    signature_electrique = relationship("SignatureElectrique", back_populates="equipement", cascade="all, delete-orphan")
    commissioning = relationship("CommissioningRecord", back_populates="equipement", uselist=False, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Equipement(tag={self.tag}, atelier={self.atelier})>"


class MesureIsolement(Base):
    """Table des mesures d'isolement"""
    __tablename__ = "mesures_isolement"

    id = Column(Integer, primary_key=True, index=True)
    equipement_id = Column(Integer, ForeignKey("equipements.id"), nullable=False)
    date_mesure = Column(DateTime, default=datetime.utcnow)

    # Résistance Terre (L1, L2, L3) en MΩ
    terre_l1_mohm = Column(Float)
    terre_l2_mohm = Column(Float)
    terre_l3_mohm = Column(Float)

    # Résistance Entre-phases (L12, L23, L31) en MΩ
    entraphases_l12_mohm = Column(Float)
    entraphases_l23_mohm = Column(Float)
    entraphases_l31_mohm = Column(Float)

    # Résistances ohmiques (U, V, W) en Ω
    resistance_u_ohm = Column(Float)
    resistance_v_ohm = Column(Float)
    resistance_w_ohm = Column(Float)

    # Statut d'alerte
    alerte_isolement = Column(Boolean, default=False)  # True si < 2 MΩ
    alerte_ohm = Column(Boolean, default=False)  # True si déséquilibre > 5%

    # Notes
    commentaire = Column(Text, nullable=True)

    # Relation
    equipement = relationship("Equipement", back_populates="mesures_isolement")

    def __repr__(self):
        return f"<MesureIsolement(equipement_id={self.equipement_id}, date={self.date_mesure})>"


class MesureVibrations(Base):
    """Table des mesures de vibrations"""
    __tablename__ = "mesures_vibrations"

    id = Column(Integer, primary_key=True, index=True)
    equipement_id = Column(Integer, ForeignKey("equipements.id"), nullable=False)
    date_mesure = Column(DateTime, default=datetime.utcnow)

    # Points de mesure
    point_mesure = Column(String(50))  # "Côté Accouplement" ou "Côté Opposé"

    # Paramètres vibratoires
    vitesse_rms_mms = Column(Float)  # Vitesse RMS en mm/s
    acceleration_g = Column(Float)  # Accélération en g
    peak_g = Column(Float)  # Peak en g (pour diagnostic)

    # Statut d'alerte selon ISO 10816
    alerte_vibrations = Column(Boolean, default=False)  # True si > 2.8 mm/s
    danger_vibrations = Column(Boolean, default=False)  # True si > 4.5 mm/s

    # Baseline (pour comparaison)
    is_baseline = Column(Boolean, default=False)

    # Notes
    commentaire = Column(Text, nullable=True)

    # Relation
    equipement = relationship("Equipement", back_populates="mesures_vibrations")

    def __repr__(self):
        return f"<MesureVibrations(equipement_id={self.equipement_id}, vitesse={self.vitesse_rms_mms})>"


class SignatureElectrique(Base):
    """Table de la signature électrique"""
    __tablename__ = "signature_electrique"

    id = Column(Integer, primary_key=True, index=True)
    equipement_id = Column(Integer, ForeignKey("equipements.id"), nullable=False)
    date_mesure = Column(DateTime, default=datetime.utcnow)

    # Paramètres électriques
    courant_vide_a = Column(Float)  # Courant à vide en A
    courant_charge_a = Column(Float)  # Courant en charge en A
    tension_l1_v = Column(Float)  # Tension L1 en V
    tension_l2_v = Column(Float)  # Tension L2 en V
    tension_l3_v = Column(Float)  # Tension L3 en V

    # Déséquilibre
    desequilibre_courant_pct = Column(Float)  # Déséquilibre courant en %

    # Alerte
    alerte_desequilibre = Column(Boolean, default=False)  # True si > 5%

    # Notes
    commentaire = Column(Text, nullable=True)

    # Relation
    equipement = relationship("Equipement", back_populates="signature_electrique")

    def __repr__(self):
        return f"<SignatureElectrique(equipement_id={self.equipement_id})>"


class CommissioningRecord(Base):
    """Enregistrement de mise en service (Commissioning / Baseline)"""
    __tablename__ = "commissioning_records"

    id = Column(Integer, primary_key=True, index=True)
    equipement_id = Column(Integer, ForeignKey("equipements.id"), unique=True, nullable=False)
    date_commissioning = Column(DateTime, default=datetime.utcnow)

    # Vibrations baseline
    vibration_baseline_mms = Column(Float)

    # Courant baseline
    courant_baseline_a = Column(Float)

    # Isolement baseline
    isolement_baseline_mohm = Column(Float)

    # Notes
    commentaire = Column(Text, nullable=True)

    # Relation
    equipement = relationship("Equipement", back_populates="commissioning")

    def __repr__(self):
        return f"<CommissioningRecord(equipement_id={self.equipement_id})>"


# Création des tables
def init_db():
    """Initialise la base de données"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Session context manager pour accès à la BD"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
