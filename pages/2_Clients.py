"""
Page de gestion des clients.
Affiche les top clients, les profils et l'historique des transactions.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from services.api_service import api
from utils.helpers import (
    dict_to_dataframe,
    export_to_csv,
    display_error_message,
    format_currency,
)

st.set_page_config(page_title="Clients", page_icon="👥", layout="wide")

# En-tête
st.title("👥 Gestion des Clients")
st.markdown("Explorez les données clients et leurs habitudes de dépenses")
st.markdown("---")


def display_top_customers():
    """Affiche les top clients par volume de dépenses."""
    st.markdown("### 🏆 Top Clients par Dépenses")

    col1, col2 = st.columns([1, 3])

    with col1:
        n_top = st.slider(
            "Nombre de clients",
            min_value=5,
            max_value=50,
            value=10,
            help="Sélectionnez le nombre de top clients à afficher",
        )

    with col2:
        st.write("")  # Espacement

    if st.button("🔄 Charger Top Clients", type="primary"):
        try:
            # Récupération des données
            top_customers = api.get_top_customers(n=n_top)

            if not top_customers:
                st.info("ℹ️ Aucun client trouvé")
                return

            # Conversion en DataFrame
            df = dict_to_dataframe(top_customers)

            # Affichage des métriques globales
            col1, col2, col3 = st.columns(3)

            with col1:
                total_spent = df["total_spent"].sum()
                st.metric("💰 Total Dépensé", format_currency(total_spent))

            with col2:
                avg_spent = df["total_spent"].mean()
                st.metric("📊 Moyenne par Client", format_currency(avg_spent))

            with col3:
                st.metric("👥 Nombre de Clients", len(df))

            st.markdown("---")

            # Graphique en barres
            st.markdown("#### 📊 Visualisation des Dépenses")

            fig = px.bar(
                df,
                x="client_id",
                y="total_spent",
                title=f"Top {n_top} Clients par Dépenses",
                labels={"client_id": "ID Client", "total_spent": "Total Dépensé (€)"},
                color="total_spent",
                color_continuous_scale="Viridis",
            )

            fig.update_layout(
                height=400,
                xaxis_title="ID Client",
                yaxis_title="Montant Total (€)",
                showlegend=False,
            )

            st.plotly_chart(fig, use_container_width=True)

            st.markdown("---")

            # Tableau détaillé avec profils
            st.markdown("#### 📋 Détails des Top Clients")

            # Préparation du DataFrame pour l'affichage
            display_data = []

            for _, row in df.iterrows():
                profile = row.get("profile", {})
                display_data.append(
                    {
                        "ID Client": row["client_id"],
                        "Total Dépensé": format_currency(row["total_spent"]),
                        "Âge": profile.get("current_age", "N/A"),
                        "Genre": profile.get("gender", "N/A"),
                        "Revenus Annuels": profile.get("yearly_income", "N/A"),
                        "Score Crédit": profile.get("credit_score", "N/A"),
                        "Adresse": profile.get("address", "N/A"),
                    }
                )

            df_display = pd.DataFrame(display_data)

            st.dataframe(df_display, use_container_width=True, hide_index=True)

            # Export CSV
            export_to_csv(df_display, filename=f"top_clients_{n_top}.csv")

        except Exception as e:
            st.error("❌ Erreur lors du chargement des top clients")
            display_error_message(e)


def display_client_search():
    """Permet de rechercher un client par ID."""
    st.markdown("### 🔍 Recherche de Client par ID")

    col1, col2 = st.columns([2, 1])

    with col1:
        client_id = st.number_input(
            "ID Client",
            min_value=1,
            value=1,
            step=1,
            help="Entrez l'ID du client à rechercher",
        )

    with col2:
        search_button = st.button("🔍 Rechercher", type="primary", use_container_width=True)

    if search_button:
        try:
            # Récupération des informations du client
            client_info = api.get_client_cards(client_id)

            if not client_info:
                st.warning(f"⚠️ Aucune information trouvée pour le client {client_id}")
                return

            # Affichage des informations
            st.success(f"✅ Client {client_id} trouvé!")

            # Informations principales
            client_data = client_info[0] if isinstance(client_info, list) else client_info

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("**Informations Personnelles**")
                st.markdown(f"- **ID:** {client_data.get('id', 'N/A')}")
                st.markdown(f"- **Âge:** {client_data.get('current_age', 'N/A')} ans")
                st.markdown(f"- **Genre:** {client_data.get('gender', 'N/A')}")

            with col2:
                st.markdown("**Informations Financières**")
                st.markdown(f"- **Revenus:** {client_data.get('yearly_income', 'N/A')}")
                st.markdown(f"- **Score Crédit:** {client_data.get('credit_score', 'N/A')}")

            with col3:
                st.markdown("**Coordonnées**")
                st.markdown(f"- **Adresse:** {client_data.get('address', 'N/A')}")

            st.markdown("---")

            # Historique des transactions du client
            st.markdown(f"### 📜 Historique des Transactions - Client {client_id}")

            tab1, tab2 = st.tabs(["Transactions Émises", "Transactions Reçues"])

            with tab1:
                try:
                    transactions_from = api.get_transactions_by_customer(
                        customer_id=client_id, limit=50
                    )

                    data_from = transactions_from.get("data", [])

                    if data_from:
                        df_from = dict_to_dataframe(data_from)

                        # Métriques
                        total_from = transactions_from.get("total", 0)
                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.metric("📤 Total Émises", total_from)

                        with col2:
                            if "amount" in df_from.columns:
                                total_amount = df_from["amount"].sum()
                                st.metric("💰 Montant Total", format_currency(total_amount))

                        with col3:
                            if "amount" in df_from.columns:
                                avg_amount = df_from["amount"].mean()
                                st.metric("📊 Montant Moyen", format_currency(avg_amount))

                        # Tableau
                        display_cols = [
                            col
                            for col in ["id", "amount", "use_chip", "date"]
                            if col in df_from.columns
                        ]

                        if display_cols:
                            df_display = df_from[display_cols].copy()

                            if "amount" in df_display.columns:
                                df_display["amount"] = df_display["amount"].apply(
                                    lambda x: format_currency(x) if pd.notna(x) else "N/A"
                                )

                            st.dataframe(df_display, use_container_width=True, hide_index=True)
                    else:
                        st.info("ℹ️ Aucune transaction émise")

                except Exception as e:
                    st.error("❌ Erreur lors du chargement des transactions émises")

            with tab2:
                try:
                    transactions_to = api.get_transactions_to_customer(
                        customer_id=client_id, limit=50
                    )

                    data_to = transactions_to.get("data", [])

                    if data_to:
                        df_to = dict_to_dataframe(data_to)

                        # Métriques
                        total_to = transactions_to.get("total", 0)
                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.metric("📥 Total Reçues", total_to)

                        with col2:
                            if "amount" in df_to.columns:
                                total_amount = df_to["amount"].sum()
                                st.metric("💰 Montant Total", format_currency(total_amount))

                        with col3:
                            if "amount" in df_to.columns:
                                avg_amount = df_to["amount"].mean()
                                st.metric("📊 Montant Moyen", format_currency(avg_amount))

                        # Tableau
                        display_cols = [
                            col for col in ["id", "amount", "use_chip", "date"] if col in df_to.columns
                        ]

                        if display_cols:
                            df_display = df_to[display_cols].copy()

                            if "amount" in df_display.columns:
                                df_display["amount"] = df_display["amount"].apply(
                                    lambda x: format_currency(x) if pd.notna(x) else "N/A"
                                )

                            st.dataframe(df_display, use_container_width=True, hide_index=True)
                    else:
                        st.info("ℹ️ Aucune transaction reçue")

                except Exception as e:
                    st.warning("⚠️ Colonne de destination non disponible dans les données")

        except Exception as e:
            st.error(f"❌ Client {client_id} non trouvé ou erreur de chargement")
            display_error_message(e)


def display_all_customers():
    """Affiche la liste paginée de tous les clients."""
    st.markdown("### 📋 Liste de Tous les Clients")

    col1, col2 = st.columns(2)

    with col1:
        page = st.number_input("Page", min_value=1, value=1, step=1)

    with col2:
        limit = st.selectbox("Clients par page", options=[10, 20, 50, 100], index=1)

    if st.button("🔄 Charger Liste", type="secondary"):
        try:
            customers_data = api.list_customers(page=page, limit=limit)

            total = customers_data.get("total_customers", 0)
            customers = customers_data.get("customers", [])

            if customers:
                st.info(f"📊 Affichage de {len(customers)} clients sur {total:,} au total")

                # Affichage sous forme de liste
                df = pd.DataFrame({"ID Client": customers})
                st.dataframe(df, use_container_width=True, hide_index=True)

                # Pagination info
                total_pages = customers_data.get("total_pages", 1)
                st.caption(f"Page {page} sur {total_pages}")

            else:
                st.info("ℹ️ Aucun client trouvé")

        except Exception as e:
            display_error_message(e)


# ==================== MAIN ====================

# Onglets principaux
tab1, tab2, tab3 = st.tabs(["🏆 Top Clients", "🔍 Recherche Client", "📋 Liste Complète"])

with tab1:
    display_top_customers()

with tab2:
    display_client_search()

with tab3:
    display_all_customers()
