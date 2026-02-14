"""
Page de gestion des transactions.
Permet de visualiser, filtrer et exporter les transactions.
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from services.api_service import api
from utils.helpers import (
    dict_to_dataframe,
    export_to_csv,
    create_pagination,
    display_error_message,
    format_currency,
    style_dataframe,
)
from config.settings import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE

st.set_page_config(page_title="Transactions", page_icon="📊", layout="wide")

# En-tête
st.title("📊 Gestion des Transactions")
st.markdown("Visualisez et filtrez les transactions bancaires")
st.markdown("---")

# Initialisation de l'état de session
if "transactions_page" not in st.session_state:
    st.session_state.transactions_page = 1


def display_filters():
    """Affiche les filtres de recherche."""
    st.markdown("### 🔍 Filtres de Recherche")

    with st.expander("Filtres Avancés", expanded=True):
        col1, col2, col3 = st.columns(3)

        with col1:
            client_id = st.number_input(
                "ID Client",
                min_value=0,
                value=0,
                help="Filtrer par ID client (0 = tous)",
            )

        with col2:
            min_amount = st.number_input(
                "Montant Min (€)",
                min_value=0.0,
                value=0.0,
                step=10.0,
                help="Montant minimum de la transaction",
            )

        with col3:
            max_amount = st.number_input(
                "Montant Max (€)",
                min_value=0.0,
                value=0.0,
                step=10.0,
                help="Montant maximum (0 = illimité)",
            )

        col4, col5 = st.columns(2)

        with col4:
            start_date = st.date_input(
                "Date de Début",
                value=None,
                help="Date de début de la période",
            )

        with col5:
            end_date = st.date_input(
                "Date de Fin",
                value=None,
                help="Date de fin de la période",
            )

        col6, col7 = st.columns(2)

        with col6:
            page_size = st.selectbox(
                "Résultats par page",
                options=[10, 25, 50, 100, 200],
                index=2,
                help="Nombre de transactions à afficher par page",
            )

        with col7:
            st.write("")  # Espacement

        # Bouton de recherche
        search_button = st.button("🔍 Rechercher", type="primary", use_container_width=True)

    # Préparer les paramètres de filtre
    filters = {
        "client_id": client_id if client_id > 0 else None,
        "min_amount": min_amount if min_amount > 0 else None,
        "max_amount": max_amount if max_amount > 0 else None,
        "start_date": start_date.isoformat() if start_date else None,
        "end_date": end_date.isoformat() if end_date else None,
    }

    return filters, page_size, search_button


def display_transactions_table(filters: dict, page_size: int):
    """
    Affiche le tableau des transactions avec pagination.

    Args:
        filters: Dictionnaire des filtres
        page_size: Nombre d'éléments par page
    """
    try:
        # Calcul de l'offset basé sur la page actuelle
        current_page = st.session_state.get("transactions_page_num", 1)
        offset = (current_page - 1) * page_size

        # Requête API avec filtres
        response = api.get_transactions(
            limit=page_size,
            offset=offset,
            **filters,
        )

        total = response.get("total", 0)
        data = response.get("data", [])

        if not data:
            st.info("ℹ️ Aucune transaction trouvée avec ces critères")
            return

        # Conversion en DataFrame
        df = dict_to_dataframe(data)

        # Affichage du total
        st.markdown(f"### 📋 Résultats ({total:,} transactions)")

        # Sélection des colonnes à afficher
        display_columns = [
            "id",
            "client_id",
            "amount",
            "use_chip",
            "date",
        ]

        # Filtrer les colonnes existantes
        available_columns = [col for col in display_columns if col in df.columns]

        if available_columns:
            df_display = df[available_columns].copy()

            # Formatage du DataFrame
            if "amount" in df_display.columns:
                df_display["amount"] = df_display["amount"].apply(
                    lambda x: format_currency(x) if pd.notna(x) else "N/A"
                )

            # Renommage des colonnes pour plus de clarté
            column_rename = {
                "id": "ID",
                "client_id": "Client ID",
                "amount": "Montant",
                "use_chip": "Type",
                "date": "Date",
            }

            df_display = df_display.rename(columns=column_rename)

            # Affichage du tableau
            st.dataframe(
                df_display,
                use_container_width=True,
                height=500,
                hide_index=True,
            )

            # Export CSV
            col1, col2 = st.columns([3, 1])
            with col2:
                export_to_csv(df_display, filename=f"transactions_{datetime.now().strftime('%Y%m%d')}.csv")

        # Pagination
        st.markdown("---")
        create_pagination(total, page_size, key="transactions_page")

        # Détails d'une transaction spécifique
        st.markdown("---")
        st.markdown("### 🔍 Détails d'une Transaction")

        transaction_id = st.number_input(
            "Entrez l'ID de la transaction",
            min_value=1,
            value=1,
            step=1,
        )

        if st.button("Voir les Détails", type="secondary"):
            try:
                transaction = api.get_transaction_by_id(transaction_id)
                st.json(transaction)
            except Exception as e:
                st.error(f"❌ Transaction {transaction_id} non trouvée")

    except Exception as e:
        st.error("❌ Erreur lors du chargement des transactions")
        display_error_message(e)


def display_recent_transactions():
    """Affiche les transactions récentes."""
    st.markdown("### ⏱️ Transactions Récentes")

    n_recent = st.slider("Nombre de transactions récentes", min_value=5, max_value=50, value=10)

    if st.button("🔄 Charger Transactions Récentes"):
        try:
            response = api.get_recent_transactions(n=n_recent)
            data = response.get("data", [])

            if data:
                df = dict_to_dataframe(data)

                # Sélection des colonnes
                display_cols = [col for col in ["id", "client_id", "amount", "use_chip", "date"] if col in df.columns]

                if display_cols:
                    df_display = df[display_cols].copy()

                    if "amount" in df_display.columns:
                        df_display["amount"] = df_display["amount"].apply(
                            lambda x: format_currency(x) if pd.notna(x) else "N/A"
                        )

                    st.dataframe(df_display, use_container_width=True, hide_index=True)
                else:
                    st.dataframe(df, use_container_width=True)
            else:
                st.info("ℹ️ Aucune transaction récente trouvée")

        except Exception as e:
            display_error_message(e)


def display_transaction_types():
    """Affiche les types de transactions disponibles."""
    with st.expander("📑 Types de Transactions Disponibles"):
        try:
            types_data = api.get_transaction_types()
            types = types_data.get("types", [])

            if types:
                st.write("Types disponibles:")
                for t in types:
                    st.markdown(f"- `{t}`")
            else:
                st.info("Aucun type de transaction disponible")

        except Exception as e:
            display_error_message(e)


# ==================== MAIN ====================

# Affichage des types de transactions
display_transaction_types()

st.markdown("---")

# Onglets principaux
tab1, tab2 = st.tabs(["🔍 Recherche Avancée", "⏱️ Transactions Récentes"])

with tab1:
    # Filtres
    filters, page_size, search_button = display_filters()

    st.markdown("---")

    # Tableau des transactions
    display_transactions_table(filters, page_size)

with tab2:
    display_recent_transactions()
