"""
Isolement Pro - Suite de Maintenance Prédictive
UI Streamlit avec architecture SQLAlchemy
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from sqlalchemy import and_, desc, func
from sqlalchemy.orm import Session
import io
import qrcode

from database import (
    init_db, SessionLocal, Equipement, MesureIsolement, 
    MesureVibrations, SignatureElectrique, CommissioningRecord
)

# --- CONFIGURATION STREAMLIT ---
st.set_page_config(
    page_title="Isolement Pro - Maintenance Prédictive",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour thème sombre "Industrial Clean"
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] {
        background-color: #0e1117;
        color: #c9d1d9;
    }
    .metric-box {
        background-color: #161b22;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #58a6ff;
        margin: 5px 0;
    }
    .alert-danger {
        background-color: #da3633;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
    .alert-warning {
        background-color: #d29922;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
    .alert-ok {
        background-color: #238636;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# --- INITIALISATION ---
init_db()

# --- FONCTIONS UTILITAIRES ---

def get_db_session() -> Session:
    """Crée une session SQLAlchemy"""
    return SessionLocal()


def generate_qr_code(tag: str) -> bytes:
    """Génère un QR Code pour un équipement"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(tag)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convertir en bytes
    byte_arr = io.BytesIO()
    img.save(byte_arr, format='PNG')
    return byte_arr.getvalue()


def calculate_isolement_status(mesure: MesureIsolement) -> tuple:
    """Détermine le statut d'alerte pour isolement IEEE 43"""
    values = [mesure.terre_l1_mohm, mesure.terre_l2_mohm, mesure.terre_l3_mohm,
              mesure.entraphases_l12_mohm, mesure.entraphases_l23_mohm, mesure.entraphases_l31_mohm]
    values = [v for v in values if v is not None and v > 0]
    
    if not values:
        return "INCONNU", "gray"
    
    min_value = min(values)
    
    if min_value < 2:
        return "🔴 CRITIQUE", "danger"
    elif min_value < 50:
        return "🟠 ALERTE", "warning"
    else:
        return "🟢 OK", "ok"


def calculate_vibration_status(mesure: MesureVibrations) -> tuple:
    """Détermine le statut d'alerte pour vibrations ISO 10816"""
    if mesure.vitesse_rms_mms is None:
        return "INCONNU", "gray"
    
    if mesure.vitesse_rms_mms > 4.5:
        return "🔴 DANGER", "danger"
    elif mesure.vitesse_rms_mms > 2.8:
        return "🟠 ALERTE", "warning"
    else:
        return "🟢 OK", "ok"


def calculate_desequilibre_ohmique(mesure: MesureIsolement) -> float:
    """Calcule le déséquilibre ohmique en %"""
    values = [mesure.resistance_u_ohm, mesure.resistance_v_ohm, mesure.resistance_w_ohm]
    values = [v for v in values if v is not None and v > 0]
    
    if len(values) < 2:
        return 0
    
    mean = sum(values) / len(values)
    desequilibre = ((max(values) - min(values)) / mean) * 100 if mean > 0 else 0
    return desequilibre


@st.cache_data(ttl=300)
def get_equipements_count(db: Session):
    """Retourne le nombre d'équipements"""
    return db.query(func.count(Equipement.id)).scalar()


@st.cache_data(ttl=300)
def get_alerte_count(db: Session):
    """Compte les équipements en alerte"""
    db = SessionLocal()
    
    # Mesures isolement < 2 MΩ
    iso_critiques = db.query(MesureIsolement).filter(
        MesureIsolement.alerte_isolement == True
    ).count()
    
    # Vibrations > 4.5 mm/s
    vib_danger = db.query(MesureVibrations).filter(
        MesureVibrations.danger_vibrations == True
    ).count()
    
    return iso_critiques + vib_danger


# --- BARRE LATÉRALE ---
st.sidebar.title("⚙️ Isolement Pro")
st.sidebar.markdown("*Suite de Maintenance Prédictive*")

page = st.sidebar.radio(
    "Navigation",
    [
        "📊 Tableau de Bord",
        "🏭 Parc Équipements",
        "🔧 Mise en Service",
        "📈 Mesures Isolement",
        "📉 Mesures Vibrations",
        "⚡ Signature Électrique",
        "📂 Export & Historique"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("🔒 Version 1.0 - Confidentiel")

# --- PAGE 1: TABLEAU DE BORD ---
if page == "📊 Tableau de Bord":
    st.header("📊 Tableau de Bord - Vue Générale")
    db = SessionLocal()
    
    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    
    total_equip = db.query(func.count(Equipement.id)).scalar()
    total_mesures = db.query(func.count(MesureIsolement.id)).scalar() + \
                    db.query(func.count(MesureVibrations.id)).scalar()
    
    # Alertes
    iso_critiques = db.query(MesureIsolement).filter(MesureIsolement.alerte_isolement == True).count()
    vib_alerts = db.query(MesureVibrations).filter(
        and_(MesureVibrations.alerte_vibrations == True, MesureVibrations.danger_vibrations == False)
    ).count()
    
    with col1:
        st.metric("🏭 Équipements", total_equip)
    
    with col2:
        st.metric("📊 Mesures", total_mesures)
    
    with col3:
        st.metric("🔴 Isolement Critique", iso_critiques)
    
    with col4:
        st.metric("🟠 Vibrations Alerte", vib_alerts)
    
    st.markdown("---")
    
    # Dernières mesures
    st.subheader("📋 Dernières Mesures par Équipement")
    
    tab1, tab2, tab3 = st.tabs(["Isolement", "Vibrations", "Signature Électrique"])
    
    with tab1:
        query = db.query(
            Equipement.tag,
            Equipement.atelier,
            MesureIsolement.date_mesure,
            MesureIsolement.terre_l1_mohm,
            MesureIsolement.entraphases_l12_mohm,
            MesureIsolement.alerte_isolement
        ).join(MesureIsolement).order_by(desc(MesureIsolement.date_mesure)).limit(10)
        
        if query.count() > 0:
            data = []
            for row in query:
                min_val = min(row[3] or 0, row[4] or 0)
                status = "🔴 CRITIQUE" if min_val < 2 else ("🟠 ALERTE" if min_val < 50 else "🟢 OK")
                data.append({
                    "Équipement": row[0],
                    "Atelier": row[1],
                    "Date": row[2].strftime("%d/%m/%Y %H:%M"),
                    "Terre L1 (MΩ)": row[3],
                    "Entre-phases L12 (MΩ)": row[4],
                    "Statut": status
                })
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.info("Aucune mesure d'isolement enregistrée.")
    
    with tab2:
        query = db.query(
            Equipement.tag,
            Equipement.atelier,
            MesureVibrations.date_mesure,
            MesureVibrations.vitesse_rms_mms,
            MesureVibrations.point_mesure
        ).join(MesureVibrations).order_by(desc(MesureVibrations.date_mesure)).limit(10)
        
        if query.count() > 0:
            data = []
            for row in query:
                status = "🔴 DANGER" if row[3] > 4.5 else ("🟠 ALERTE" if row[3] > 2.8 else "🟢 OK")
                data.append({
                    "Équipement": row[0],
                    "Atelier": row[1],
                    "Date": row[2].strftime("%d/%m/%Y %H:%M"),
                    "Vitesse RMS (mm/s)": row[3],
                    "Point": row[4],
                    "Statut": status
                })
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.info("Aucune mesure de vibrations enregistrée.")
    
    with tab3:
        query = db.query(
            Equipement.tag,
            Equipement.atelier,
            SignatureElectrique.date_mesure,
            SignatureElectrique.courant_charge_a,
            SignatureElectrique.desequilibre_courant_pct
        ).join(SignatureElectrique).order_by(desc(SignatureElectrique.date_mesure)).limit(10)
        
        if query.count() > 0:
            data = []
            for row in query:
                status = "🟠 ALERTE" if (row[4] or 0) > 5 else "🟢 OK"
                data.append({
                    "Équipement": row[0],
                    "Atelier": row[1],
                    "Date": row[2].strftime("%d/%m/%Y %H:%M"),
                    "Courant Charge (A)": row[3],
                    "Déséquilibre (%)": row[4],
                    "Statut": status
                })
            st.dataframe(pd.DataFrame(data), use_container_width=True)
        else:
            st.info("Aucune signature électrique enregistrée.")


# --- PAGE 2: PARC ÉQUIPEMENTS ---
elif page == "🏭 Parc Équipements":
    st.header("🏭 Gestion du Parc Équipements")
    db = SessionLocal()
    
    tab1, tab2 = st.tabs(["Ajouter Équipement", "Consulter Parc"])
    
    with tab1:
        st.subheader("➕ Enregistrer un nouvel équipement")
        
        with st.form("form_equipement", clear_on_submit=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                tag = st.text_input("Tag/Identifiant (unique)", placeholder="EQ-001")
                puissance = st.number_input("Puissance (kW)", min_value=0.0, value=15.0)
            
            with col2:
                atelier = st.selectbox(
                    "Atelier",
                    ["CONCASSAGE", "CRU & FOUR", "CIMENT & ENSACHAGE", "CORPS DE CHAUFFE", "UTILITÉS"]
                )
                courant = st.number_input("Courant Nominal (A)", min_value=0.0, value=30.0)
            
            with col3:
                vitesse = st.number_input("Vitesse (tr/min)", min_value=0.0, value=1500.0)
                type_roulements = st.text_input("Type de Roulements", placeholder="SKF 6308")
            
            if st.form_submit_button("💾 Enregistrer Équipement"):
                try:
                    # Vérifier doublon
                    existing = db.query(Equipement).filter(Equipement.tag == tag).first()
                    if existing:
                        st.error(f"❌ Tag '{tag}' déjà existant !")
                    else:
                        # Générer QR Code
                        qr_data = generate_qr_code(tag)
                        
                        # Créer équipement
                        equipement = Equipement(
                            tag=tag,
                            atelier=atelier,
                            puissance_kw=puissance,
                            courant_nominal_a=courant,
                            vitesse_rpm=vitesse,
                            type_roulements=type_roulements,
                            qr_code=qr_data
                        )
                        
                        db.add(equipement)
                        db.commit()
                        
                        st.success(f"✅ Équipement '{tag}' créé avec succès !")
                        st.balloons()
                except Exception as e:
                    st.error(f"Erreur : {str(e)}")
    
    with tab2:
        st.subheader("📋 Parc d'équipements")
        
        equipements = db.query(Equipement).all()
        
        if equipements:
            # Filtre
            col1, col2 = st.columns(2)
            with col1:
                filtre_atelier = st.multiselect(
                    "Filtrer par atelier",
                    [e.atelier for e in equipements]
                )
            
            # Afficher équipements
            for equip in equipements:
                if filtre_atelier and equip.atelier not in filtre_atelier:
                    continue
                
                with st.container():
                    st.divider()
                    col1, col2, col3 = st.columns([2, 3, 1])
                    
                    with col1:
                        st.subheader(f"📍 {equip.tag}")
                        st.caption(equip.atelier)
                    
                    with col2:
                        st.write(f"**Puissance:** {equip.puissance_kw} kW")
                        st.write(f"**Courant:** {equip.courant_nominal_a} A | **Vitesse:** {equip.vitesse_rpm} tr/min")
                        st.write(f"**Roulements:** {equip.type_roulements or 'Non spécifié'}")
                    
                    with col3:
                        if equip.qr_code:
                            st.image(equip.qr_code, width=100)
                    
                    # Actions
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("📥 Télécharger QR Code", key=f"qr_{equip.id}"):
                            st.download_button(
                                label="📥 QR Code PNG",
                                data=equip.qr_code,
                                file_name=f"QR_{equip.tag}.png",
                                mime="image/png"
                            )
                    
                    with col_b:
                        if st.button("🗑️ Supprimer", key=f"del_{equip.id}"):
                            db.delete(equip)
                            db.commit()
                            st.success("Équipement supprimé")
                            st.rerun()
        else:
            st.info("Aucun équipement enregistré. Commencez par ajouter un équipement.")


# --- PAGE 3: MISE EN SERVICE (COMMISSIONING) ---
elif page == "🔧 Mise en Service":
    st.header("🔧 Module de Mise en Service (Commissioning)")
    db = SessionLocal()
    
    st.info("""
    La mise en service (Commissioning) établit les valeurs de **Baseline** servant de référence 
    pour toute la vie de l'équipement. Ces données initiales permettent de détecter les dégradations futures.
    """)
    
    equipements = db.query(Equipement).all()
    
    if equipements:
        equip_options = {e.tag: e for e in equipements}
        selected_tag = st.selectbox("Sélectionner l'équipement", list(equip_options.keys()))
        selected_equip = equip_options[selected_tag]
        
        # Vérifier si déjà commissionné
        existing_commissioning = db.query(CommissioningRecord).filter(
            CommissioningRecord.equipement_id == selected_equip.id
        ).first()
        
        if existing_commissioning:
            st.warning(f"⚠️ Cet équipement a déjà été commissionné le {existing_commissioning.date_commissioning.strftime('%d/%m/%Y')}")
            if st.button("🔄 Renouveler le Commissioning"):
                db.delete(existing_commissioning)
                db.commit()
                st.rerun()
        
        with st.form("form_commissioning"):
            st.subheader("📊 Enregistrer les données de Baseline")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                vib_baseline = st.number_input("Vibration Baseline (mm/s RMS)", min_value=0.0, value=1.5)
                st.caption("Vitesse de vibration à vide ou en régime nominal")
            
            with col2:
                courant_baseline = st.number_input("Courant Baseline (A)", min_value=0.0, value=selected_equip.courant_nominal_a)
                st.caption("Courant de référence en charge")
            
            with col3:
                isolement_baseline = st.number_input("Isolement Baseline (MΩ)", min_value=0.0, value=100.0)
                st.caption("Résistance d'isolement minimale mesurée")
            
            commentaire = st.text_area("📝 Observations / Conditions de mesure")
            
            if st.form_submit_button("✅ Confirmer le Commissioning"):
                commissioning = CommissioningRecord(
                    equipement_id=selected_equip.id,
                    vibration_baseline_mms=vib_baseline,
                    courant_baseline_a=courant_baseline,
                    isolement_baseline_mohm=isolement_baseline,
                    commentaire=commentaire
                )
                
                db.add(commissioning)
                db.commit()
                
                st.success(f"✅ Baseline enregistrée pour {selected_tag}")
                st.balloons()
    else:
        st.warning("Aucun équipement disponible. Créez d'abord un équipement.")


# --- PAGE 4: MESURES ISOLEMENT ---
elif page == "📈 Mesures Isolement":
    st.header("📈 Enregistrement des Mesures d'Isolement")
    db = SessionLocal()
    
    tab1, tab2, tab3 = st.tabs(["Nouvelle Mesure", "Historique", "Analyse Tendance"])
    
    with tab1:
        equipements = db.query(Equipement).all()
        
        if equipements:
            equip_options = {e.tag: e for e in equipements}
            selected_tag = st.selectbox("Sélectionner l'équipement", list(equip_options.keys()))
            selected_equip = equip_options[selected_tag]
            
            with st.form("form_mesure_isolement", clear_on_submit=True):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Résistance Terre (MΩ)")
                    terre_l1 = st.number_input("L1 → Terre", min_value=0.0, value=50.0, key="l1_iso")
                    terre_l2 = st.number_input("L2 → Terre", min_value=0.0, value=50.0, key="l2_iso")
                    terre_l3 = st.number_input("L3 → Terre", min_value=0.0, value=50.0, key="l3_iso")
                
                with col2:
                    st.subheader("Résistance Entre-phases (MΩ)")
                    entraphases_l12 = st.number_input("L1 - L2", min_value=0.0, value=100.0, key="l12")
                    entraphases_l23 = st.number_input("L2 - L3", min_value=0.0, value=100.0, key="l23")
                    entraphases_l31 = st.number_input("L3 - L1", min_value=0.0, value=100.0, key="l31")
                
                st.divider()
                st.subheader("Résistance Ohmique (Ω)")
                col3, col4, col5 = st.columns(3)
                
                with col3:
                    res_u = st.number_input("R-U", min_value=0.0, value=1.5, format="%.3f", key="res_u")
                
                with col4:
                    res_v = st.number_input("R-V", min_value=0.0, value=1.5, format="%.3f", key="res_v")
                
                with col5:
                    res_w = st.number_input("R-W", min_value=0.0, value=1.5, format="%.3f", key="res_w")
                
                commentaire = st.text_area("📝 Commentaires")
                
                if st.form_submit_button("💾 Enregistrer la Mesure"):
                    # Calculer alertes
                    min_terre = min(terre_l1, terre_l2, terre_l3)
                    alerte_iso = min_terre < 2
                    
                    # Calculer déséquilibre ohmique
                    ohm_values = [res_u, res_v, res_w]
                    mean_ohm = sum(ohm_values) / 3 if all(v > 0 for v in ohm_values) else 1
                    desequilibre = ((max(ohm_values) - min(ohm_values)) / mean_ohm * 100) if mean_ohm > 0 else 0
                    alerte_ohm = desequilibre > 5
                    
                    mesure = MesureIsolement(
                        equipement_id=selected_equip.id,
                        terre_l1_mohm=terre_l1,
                        terre_l2_mohm=terre_l2,
                        terre_l3_mohm=terre_l3,
                        entraphases_l12_mohm=entraphases_l12,
                        entraphases_l23_mohm=entraphases_l23,
                        entraphases_l31_mohm=entraphases_l31,
                        resistance_u_ohm=res_u,
                        resistance_v_ohm=res_v,
                        resistance_w_ohm=res_w,
                        alerte_isolement=alerte_iso,
                        alerte_ohm=alerte_ohm,
                        commentaire=commentaire
                    )
                    
                    db.add(mesure)
                    db.commit()
                    
                    st.success("✅ Mesure enregistrée avec succès")
                    st.balloons()
        else:
            st.warning("Créez d'abord un équipement.")
    
    with tab2:
        st.subheader("📋 Historique des mesures d'isolement")
        
        mesures = db.query(
            MesureIsolement, Equipement
        ).join(Equipement).order_by(desc(MesureIsolement.date_mesure)).all()
        
        if mesures:
            data = []
            for mesure, equip in mesures:
                min_terre = min(mesure.terre_l1_mohm or 0, mesure.terre_l2_mohm or 0, mesure.terre_l3_mohm or 0)
                status = "🔴 CRITIQUE" if min_terre < 2 else ("🟠 ALERTE" if min_terre < 50 else "🟢 OK")
                
                data.append({
                    "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                    "Équipement": equip.tag,
                    "Atelier": equip.atelier,
                    "L1-Terre (MΩ)": mesure.terre_l1_mohm,
                    "L1-L2 (MΩ)": mesure.entraphases_l12_mohm,
                    "R-U (Ω)": mesure.resistance_u_ohm,
                    "Statut": status,
                    "Observations": mesure.commentaire or ""
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            
            # Export
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Télécharger Historique (CSV)", csv, "isolement_historique.csv", "text/csv")
        else:
            st.info("Aucune mesure d'isolement enregistrée.")
    
    with tab3:
        st.subheader("📈 Analyse de Tendance")
        
        equipements = db.query(Equipement).all()
        if equipements:
            selected_tag = st.selectbox("Sélectionner un équipement", [e.tag for e in equipements], key="trend_iso")
            selected_equip = next(e for e in equipements if e.tag == selected_tag)
            
            mesures = db.query(MesureIsolement).filter(
                MesureIsolement.equipement_id == selected_equip.id
            ).order_by(MesureIsolement.date_mesure).all()
            
            if mesures:
                data_trend = []
                for mesure in mesures:
                    min_terre = min(mesure.terre_l1_mohm or 0, mesure.terre_l2_mohm or 0, mesure.terre_l3_mohm or 0)
                    data_trend.append({
                        "Date": mesure.date_mesure,
                        "L1-Terre": mesure.terre_l1_mohm,
                        "L2-Terre": mesure.terre_l2_mohm,
                        "L3-Terre": mesure.terre_l3_mohm,
                        "Min Terre": min_terre
                    })
                
                df_trend = pd.DataFrame(data_trend)
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=df_trend["Date"], y=df_trend["L1-Terre"], name="L1-Terre", mode='lines+markers'))
                fig.add_trace(go.Scatter(x=df_trend["Date"], y=df_trend["L2-Terre"], name="L2-Terre", mode='lines+markers'))
                fig.add_trace(go.Scatter(x=df_trend["Date"], y=df_trend["L3-Terre"], name="L3-Terre", mode='lines+markers'))
                fig.add_hline(y=2, line_dash="dash", line_color="red", annotation_text="Seuil Critique")
                fig.add_hline(y=50, line_dash="dash", line_color="orange", annotation_text="Seuil Alerte")
                
                fig.update_layout(
                    title=f"Tendance Isolement - {selected_tag}",
                    xaxis_title="Date",
                    yaxis_title="Résistance (MΩ)",
                    hovermode="x unified",
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Aucune mesure disponible pour cet équipement.")


# --- PAGE 5: MESURES VIBRATIONS ---
elif page == "📉 Mesures Vibrations":
    st.header("📉 Enregistrement des Mesures de Vibrations")
    db = SessionLocal()
    
    tab1, tab2, tab3 = st.tabs(["Nouvelle Mesure", "Historique", "Analyse Tendance"])
    
    with tab1:
        equipements = db.query(Equipement).all()
        
        if equipements:
            equip_options = {e.tag: e for e in equipements}
            selected_tag = st.selectbox("Sélectionner l'équipement", list(equip_options.keys()), key="equip_vib")
            selected_equip = equip_options[selected_tag]
            
            with st.form("form_mesure_vibrations", clear_on_submit=True):
                col1, col2 = st.columns(2)
                
                with col1:
                    point_mesure = st.selectbox("Point de Mesure", ["Côté Accouplement", "Côté Opposé"])
                    vitesse_rms = st.number_input("Vitesse RMS (mm/s)", min_value=0.0, value=1.5)
                
                with col2:
                    acceleration = st.number_input("Accélération (g)", min_value=0.0, value=0.5)
                    peak = st.number_input("Peak (g)", min_value=0.0, value=1.0)
                
                is_baseline = st.checkbox("✓ Enregistrer comme Baseline")
                commentaire = st.text_area("📝 Commentaires")
                
                if st.form_submit_button("💾 Enregistrer la Mesure"):
                    # Calculer alertes ISO 10816
                    alerte_vib = vitesse_rms > 2.8
                    danger_vib = vitesse_rms > 4.5
                    
                    mesure = MesureVibrations(
                        equipement_id=selected_equip.id,
                        point_mesure=point_mesure,
                        vitesse_rms_mms=vitesse_rms,
                        acceleration_g=acceleration,
                        peak_g=peak,
                        alerte_vibrations=alerte_vib,
                        danger_vibrations=danger_vib,
                        is_baseline=is_baseline,
                        commentaire=commentaire
                    )
                    
                    db.add(mesure)
                    db.commit()
                    
                    st.success("✅ Mesure enregistrée avec succès")
                    st.balloons()
        else:
            st.warning("Créez d'abord un équipement.")
    
    with tab2:
        st.subheader("📋 Historique des mesures de vibrations")
        
        mesures = db.query(
            MesureVibrations, Equipement
        ).join(Equipement).order_by(desc(MesureVibrations.date_mesure)).all()
        
        if mesures:
            data = []
            for mesure, equip in mesures:
                if mesure.vitesse_rms_mms > 4.5:
                    status = "🔴 DANGER"
                elif mesure.vitesse_rms_mms > 2.8:
                    status = "🟠 ALERTE"
                else:
                    status = "🟢 OK"
                
                data.append({
                    "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                    "Équipement": equip.tag,
                    "Atelier": equip.atelier,
                    "Point": mesure.point_mesure,
                    "Vitesse (mm/s)": mesure.vitesse_rms_mms,
                    "Accélération (g)": mesure.acceleration_g,
                    "Statut": status,
                    "Baseline": "✓" if mesure.is_baseline else ""
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Télécharger Historique (CSV)", csv, "vibrations_historique.csv", "text/csv")
        else:
            st.info("Aucune mesure de vibrations enregistrée.")
    
    with tab3:
        st.subheader("📈 Analyse de Tendance Vibratoire")
        
        equipements = db.query(Equipement).all()
        if equipements:
            selected_tag = st.selectbox("Sélectionner un équipement", [e.tag for e in equipements], key="trend_vib")
            selected_equip = next(e for e in equipements if e.tag == selected_tag)
            
            mesures = db.query(MesureVibrations).filter(
                MesureVibrations.equipement_id == selected_equip.id
            ).order_by(MesureVibrations.date_mesure).all()
            
            if mesures:
                data_trend = [(m.date_mesure, m.vitesse_rms_mms) for m in mesures]
                df_trend = pd.DataFrame(data_trend, columns=["Date", "Vitesse RMS"])
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=df_trend["Date"], y=df_trend["Vitesse RMS"], 
                                         name="Vitesse RMS", mode='lines+markers', line_color='blue'))
                fig.add_hline(y=2.8, line_dash="dash", line_color="orange", annotation_text="Seuil Alerte")
                fig.add_hline(y=4.5, line_dash="dash", line_color="red", annotation_text="Seuil Danger")
                
                fig.update_layout(
                    title=f"Tendance Vibratoire - {selected_tag}",
                    xaxis_title="Date",
                    yaxis_title="Vitesse RMS (mm/s)",
                    hovermode="x unified",
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Aucune mesure disponible pour cet équipement.")


# --- PAGE 6: SIGNATURE ÉLECTRIQUE ---
elif page == "⚡ Signature Électrique":
    st.header("⚡ Signature Électrique")
    db = SessionLocal()
    
    tab1, tab2 = st.tabs(["Nouvelle Mesure", "Historique"])
    
    with tab1:
        equipements = db.query(Equipement).all()
        
        if equipements:
            equip_options = {e.tag: e for e in equipements}
            selected_tag = st.selectbox("Sélectionner l'équipement", list(equip_options.keys()), key="equip_sig")
            selected_equip = equip_options[selected_tag]
            
            with st.form("form_signature_electrique", clear_on_submit=True):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Courants (A)")
                    courant_vide = st.number_input("Courant à Vide", min_value=0.0, value=5.0)
                    courant_charge = st.number_input("Courant en Charge", min_value=0.0, value=selected_equip.courant_nominal_a)
                
                with col2:
                    st.subheader("Tensions (V)")
                    tension_l1 = st.number_input("Tension L1", min_value=0.0, value=400.0)
                    tension_l2 = st.number_input("Tension L2", min_value=0.0, value=400.0)
                    tension_l3 = st.number_input("Tension L3", min_value=0.0, value=400.0)
                
                # Calcul auto du déséquilibre
                currents = [courant_vide, courant_charge]
                mean_current = sum(currents) / len(currents) if all(c > 0 for c in currents) else 1
                desequilibre = ((max(currents) - min(currents)) / mean_current * 100) if mean_current > 0 else 0
                
                st.metric("Déséquilibre Courant", f"{desequilibre:.2f}%")
                
                commentaire = st.text_area("📝 Commentaires")
                
                if st.form_submit_button("💾 Enregistrer la Signature"):
                    alerte_desiq = desequilibre > 5
                    
                    signature = SignatureElectrique(
                        equipement_id=selected_equip.id,
                        courant_vide_a=courant_vide,
                        courant_charge_a=courant_charge,
                        tension_l1_v=tension_l1,
                        tension_l2_v=tension_l2,
                        tension_l3_v=tension_l3,
                        desequilibre_courant_pct=desequilibre,
                        alerte_desequilibre=alerte_desiq,
                        commentaire=commentaire
                    )
                    
                    db.add(signature)
                    db.commit()
                    
                    st.success("✅ Signature électrique enregistrée")
                    st.balloons()
        else:
            st.warning("Créez d'abord un équipement.")
    
    with tab2:
        st.subheader("📋 Historique des signatures électriques")
        
        signatures = db.query(
            SignatureElectrique, Equipement
        ).join(Equipement).order_by(desc(SignatureElectrique.date_mesure)).all()
        
        if signatures:
            data = []
            for sig, equip in signatures:
                status = "🟠 ALERTE" if (sig.desequilibre_courant_pct or 0) > 5 else "🟢 OK"
                
                data.append({
                    "Date": sig.date_mesure.strftime("%d/%m/%Y %H:%M"),
                    "Équipement": equip.tag,
                    "Atelier": equip.atelier,
                    "Courant Vide (A)": sig.courant_vide_a,
                    "Courant Charge (A)": sig.courant_charge_a,
                    "Tension L1 (V)": sig.tension_l1_v,
                    "Déséquilibre (%)": sig.desequilibre_courant_pct,
                    "Statut": status
                })
            
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
            
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Télécharger Historique (CSV)", csv, "signature_historique.csv", "text/csv")
        else:
            st.info("Aucune signature électrique enregistrée.")


# --- PAGE 7: EXPORT & HISTORIQUE ---
elif page == "📂 Export & Historique":
    st.header("📂 Export & Historique Complet")
    db = SessionLocal()
    
    tab1, tab2 = st.tabs(["Export Global", "Export par Équipement"])
    
    with tab1:
        st.subheader("📊 Exporter tout l'historique")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📥 Isolement Complet"):
                mesures = db.query(MesureIsolement, Equipement).join(Equipement).order_by(desc(MesureIsolement.date_mesure)).all()
                
                data = []
                for mesure, equip in mesures:
                    data.append({
                        "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                        "Équipement": equip.tag,
                        "Atelier": equip.atelier,
                        "L1-Terre (MΩ)": mesure.terre_l1_mohm,
                        "L2-Terre (MΩ)": mesure.terre_l2_mohm,
                        "L3-Terre (MΩ)": mesure.terre_l3_mohm,
                        "L1-L2 (MΩ)": mesure.entraphases_l12_mohm,
                        "L2-L3 (MΩ)": mesure.entraphases_l23_mohm,
                        "L3-L1 (MΩ)": mesure.entraphases_l31_mohm,
                        "R-U (Ω)": mesure.resistance_u_ohm,
                        "R-V (Ω)": mesure.resistance_v_ohm,
                        "R-W (Ω)": mesure.resistance_w_ohm,
                        "Observations": mesure.commentaire or ""
                    })
                
                df = pd.DataFrame(data)
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button("📥 Isolement.csv", csv, "isolement_complet.csv", "text/csv")
        
        with col2:
            if st.button("📥 Vibrations Complet"):
                mesures = db.query(MesureVibrations, Equipement).join(Equipement).order_by(desc(MesureVibrations.date_mesure)).all()
                
                data = []
                for mesure, equip in mesures:
                    data.append({
                        "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                        "Équipement": equip.tag,
                        "Atelier": equip.atelier,
                        "Point": mesure.point_mesure,
                        "Vitesse RMS (mm/s)": mesure.vitesse_rms_mms,
                        "Accélération (g)": mesure.acceleration_g,
                        "Peak (g)": mesure.peak_g,
                        "Baseline": "Oui" if mesure.is_baseline else "Non"
                    })
                
                df = pd.DataFrame(data)
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button("📥 Vibrations.csv", csv, "vibrations_complet.csv", "text/csv")
        
        with col3:
            if st.button("📥 Signature Électrique"):
                signatures = db.query(SignatureElectrique, Equipement).join(Equipement).order_by(desc(SignatureElectrique.date_mesure)).all()
                
                data = []
                for sig, equip in signatures:
                    data.append({
                        "Date": sig.date_mesure.strftime("%d/%m/%Y %H:%M"),
                        "Équipement": equip.tag,
                        "Atelier": equip.atelier,
                        "Courant Vide (A)": sig.courant_vide_a,
                        "Courant Charge (A)": sig.courant_charge_a,
                        "Tension L1 (V)": sig.tension_l1_v,
                        "Tension L2 (V)": sig.tension_l2_v,
                        "Tension L3 (V)": sig.tension_l3_v,
                        "Déséquilibre (%)": sig.desequilibre_courant_pct
                    })
                
                df = pd.DataFrame(data)
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button("📥 Signature.csv", csv, "signature_complet.csv", "text/csv")
    
    with tab2:
        st.subheader("📋 Export par Équipement")
        
        equipements = db.query(Equipement).all()
        
        if equipements:
            selected_tag = st.selectbox("Sélectionner un équipement", [e.tag for e in equipements], key="export_equip")
            selected_equip = next(e for e in equipements if e.tag == selected_tag)
            
            # Récupérer tout l'historique
            mesures_iso = db.query(MesureIsolement).filter(
                MesureIsolement.equipement_id == selected_equip.id
            ).order_by(desc(MesureIsolement.date_mesure)).all()
            
            mesures_vib = db.query(MesureVibrations).filter(
                MesureVibrations.equipement_id == selected_equip.id
            ).order_by(desc(MesureVibrations.date_mesure)).all()
            
            signatures = db.query(SignatureElectrique).filter(
                SignatureElectrique.equipement_id == selected_equip.id
            ).order_by(desc(SignatureElectrique.date_mesure)).all()
            
            # Export Excel multi-feuilles
            if st.button(f"📥 Exporter tout pour {selected_tag}"):
                with io.BytesIO() as output:
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        # Feuille Isolement
                        if mesures_iso:
                            data_iso = []
                            for mesure in mesures_iso:
                                data_iso.append({
                                    "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                                    "L1-Terre (MΩ)": mesure.terre_l1_mohm,
                                    "L2-Terre (MΩ)": mesure.terre_l2_mohm,
                                    "L3-Terre (MΩ)": mesure.terre_l3_mohm,
                                    "L1-L2 (MΩ)": mesure.entraphases_l12_mohm,
                                    "L2-L3 (MΩ)": mesure.entraphases_l23_mohm,
                                    "L3-L1 (MΩ)": mesure.entraphases_l31_mohm,
                                    "R-U (Ω)": mesure.resistance_u_ohm,
                                    "R-V (Ω)": mesure.resistance_v_ohm,
                                    "R-W (Ω)": mesure.resistance_w_ohm,
                                    "Observations": mesure.commentaire or ""
                                })
                            
                            pd.DataFrame(data_iso).to_excel(writer, sheet_name='Isolement', index=False)
                        
                        # Feuille Vibrations
                        if mesures_vib:
                            data_vib = []
                            for mesure in mesures_vib:
                                data_vib.append({
                                    "Date": mesure.date_mesure.strftime("%d/%m/%Y %H:%M"),
                                    "Point": mesure.point_mesure,
                                    "Vitesse RMS (mm/s)": mesure.vitesse_rms_mms,
                                    "Accélération (g)": mesure.acceleration_g,
                                    "Peak (g)": mesure.peak_g,
                                    "Baseline": "Oui" if mesure.is_baseline else "Non"
                                })
                            
                            pd.DataFrame(data_vib).to_excel(writer, sheet_name='Vibrations', index=False)
                        
                        # Feuille Signature Électrique
                        if signatures:
                            data_sig = []
                            for sig in signatures:
                                data_sig.append({
                                    "Date": sig.date_mesure.strftime("%d/%m/%Y %H:%M"),
                                    "Courant Vide (A)": sig.courant_vide_a,
                                    "Courant Charge (A)": sig.courant_charge_a,
                                    "Tension L1 (V)": sig.tension_l1_v,
                                    "Tension L2 (V)": sig.tension_l2_v,
                                    "Tension L3 (V)": sig.tension_l3_v,
                                    "Déséquilibre (%)": sig.desequilibre_courant_pct
                                })
                            
                            pd.DataFrame(data_sig).to_excel(writer, sheet_name='Signature', index=False)
                    
                    excel_data = output.getvalue()
                
                st.download_button(
                    label="📥 Télécharger Excel",
                    data=excel_data,
                    file_name=f"Historique_{selected_tag}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        else:
            st.warning("Aucun équipement disponible.")

# Footer
st.markdown("---")
st.markdown("*Isolement Pro v1.0 - Suite de Maintenance Prédictive | Développé avec Streamlit, SQLAlchemy & Plotly*")
