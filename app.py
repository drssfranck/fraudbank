"""
Application Streamlit - Banking Transaction Analytics
Point d'entrée principal de l'application.
"""

import streamlit as st
from config.settings import PAGE_CONFIG
from services.api_service import api
from utils.helpers import display_error_message, get_color_by_status

# Configuration de la page
st.set_page_config(**PAGE_CONFIG)

# CSS personnalisé pour une interface moderne
st.markdown(
    """
    <style>
    /* En-tête principal */
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #FF4B4B;
        margin-bottom: 0.5rem;
    }

    /* Cartes de statistiques */
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    /* Badges de statut */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.875rem;
    }

    .status-ok {
        background-color: #09AB3B;
        color: white;
    }

    .status-degraded {
        background-color: #FFA500;
        color: white;
    }

    /* Amélioration des tableaux */
    .dataframe {
        font-size: 0.9rem;
    }

    /* Boutons personnalisés */
    .stButton>button {
        border-radius: 5px;
        font-weight: 500;
    }

    /* Sidebar */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def display_sidebar():
    """Affiche la barre latérale avec les informations système."""
    with st.sidebar:
        st.markdown("### 🏦 Banking Analytics")
        st.markdown("---")

        # Récupération des informations système
        try:
            # Informations de base de l'API
            root_info = api.get_root_info()
            st.markdown(f"**Version:** {root_info.get('version', 'N/A')}")
            st.markdown(f"**App:** {root_info.get('app_name', 'N/A')}")

            # État de santé du système
            health = api.get_health()
            status = health.get("status", "unknown")
            status_color = get_color_by_status(status)

            st.markdown("---")
            st.markdown("### 🔍 État du Système")

            # Badge de statut
            st.markdown(
                f'<span class="status-badge status-{status}" style="background-color: {status_color};">'
                f'{status.upper()}</span>',
                unsafe_allow_html=True,
            )

            # Métriques système
            st.markdown(f"**Uptime:** {health.get('uptime', 'N/A')}")
            st.markdown(f"**Latence:** {health.get('latency', 'N/A')}")

            # Datasets chargés
            details = health.get("details", {})
            counts = details.get("counts", {})

            st.markdown("---")
            st.markdown("### 📊 Datasets")
            st.markdown(f"**Transactions:** {counts.get('transactions', 0):,}")
            st.markdown(f"**Utilisateurs:** {counts.get('users', 0):,}")
            st.markdown(f"**Codes MCC:** {counts.get('mcc_codes', 0):,}")

            # Datasets manquants (si applicable)
            missing = details.get("missing_datasets", [])
            if missing:
                st.warning(f"⚠️ Datasets manquants: {', '.join(missing)}")

        except Exception as e:
            st.error("❌ Impossible de récupérer l'état du système")
            st.caption(f"Erreur: {str(e)}")

        st.markdown("---")

        # Navigation rapide
        st.markdown("### 🧭 Navigation")
        st.page_link("app.py", label="🏠 Accueil", icon="🏠")
        st.page_link("pages/1_Transactions.py", label="📊 Transactions", icon="📊")
        st.page_link("pages/2_Clients.py", label="👥 Clients", icon="👥")
        st.page_link("pages/3_Analytics.py", label="📈 Analytics", icon="📈")
        st.page_link("pages/4_Fraude.py", label="🚨 Détection Fraude", icon="🚨")

        st.markdown("---")
        st.caption("Développé avec ❤️ par l'équipe Idriss MBE")


def display_home():
    """Affiche la page d'accueil."""
    # En-tête principal
    st.markdown('<h1 class="main-header">🏦 Banking Transaction Analytics</h1>', unsafe_allow_html=True)
    st.markdown("### Plateforme d'analyse des transactions bancaires")
    st.markdown("---")

    # Récupération des statistiques globales
    try:
        stats = api.get_stats_overview()

        # Affichage des KPIs en colonnes
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="📊 Total Transactions",
                value=f"{stats.get('total_transactions', 0):,}",
                help="Nombre total de transactions dans le système",
            )

        with col2:
            fraud_rate = stats.get("fraud_rate", 0)
            st.metric(
                label="🚨 Taux de Fraude",
                value=f"{fraud_rate * 100:.3f}%",
                delta=f"{fraud_rate * 100:.3f}%",
                delta_color="inverse",
                help="Pourcentage de transactions frauduleuses détectées",
            )

        with col3:
            st.metric(
                label="💰 Montant Moyen",
                value=f"{stats.get('avg_amount', 0):,.2f} €",
                help="Montant moyen par transaction",
            )

        with col4:
            st.metric(
                label="🔧 Type Principal",
                value=stats.get("most_common_type", "N/A"),
                help="Type de transaction le plus fréquent",
            )

    except Exception as e:
        st.error("❌ Impossible de charger les statistiques")
        display_error_message(e)

    st.markdown("---")

    # Section des fonctionnalités
    st.markdown("### 🚀 Fonctionnalités Disponibles")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            #### 📊 Gestion des Transactions
            - Visualisation des transactions en temps réel
            - Filtrage avancé par montant, date, client
            - Export CSV des données
            - Recherche par ID de transaction
            - Transactions récentes
            """
        )

        st.markdown(
            """
            #### 👥 Gestion des Clients
            - Liste complète des clients
            - Top clients par dépenses
            - Profil détaillé des clients
            - Historique des transactions par client
            """
        )

    with col2:
        st.markdown(
            """
            #### 📈 Analytics & Statistiques
            - Distribution des montants
            - Tendances journalières
            - Statistiques par type de transaction
            - Graphiques interactifs
            - Tableaux de bord personnalisés
            """
        )

        st.markdown(
            """
            #### 🚨 Détection de Fraude
            - Analyse des fraudes par type
            - Prédiction de fraude en temps réel
            - Métriques de performance (précision, rappel)
            - Résumé global des fraudes
            """
        )

    st.markdown("---")

    # Section "Commencer"
    st.markdown("### 🎯 Commencez l'Exploration")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("📊 Voir Transactions", use_container_width=True, type="primary"):
            st.switch_page("pages/1_Transactions.py")

    with col2:
        if st.button("👥 Gérer Clients", use_container_width=True):
            st.switch_page("pages/2_Clients.py")

    with col3:
        if st.button("📈 Analytics", use_container_width=True):
            st.switch_page("pages/3_Analytics.py")

    with col4:
        if st.button("🚨 Détecter Fraude", use_container_width=True):
            st.switch_page("pages/4_Fraude.py")

    st.markdown("---")

    # Informations sur l'équipe
    try:
        root_info = api.get_root_info()
        team = root_info.get("team", [])

        if team:
            st.markdown("### 👨‍💻 Équipe de Développement")

            for member in team:
                with st.expander(f"**{member.get('name', 'N/A')}** - {member.get('role', 'N/A')}"):
                    st.markdown(f"📧 Email: {member.get('email', 'N/A')}")

    except Exception:
        pass


# Point d'entrée principal
if __name__ == "__main__":
    display_sidebar()
    display_home()
