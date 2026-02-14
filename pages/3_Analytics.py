"""
Page d'analytics et de visualisations.
Affiche des graphiques interactifs et des statistiques détaillées.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from services.api_service import api
from utils.helpers import (
    dict_to_dataframe,
    display_error_message,
    format_currency,
)

st.set_page_config(page_title="Analytics", page_icon="📈", layout="wide")

# En-tête
st.title("📈 Analytics & Statistiques")
st.markdown("Visualisations interactives des données transactionnelles")
st.markdown("---")


def display_overview_stats():
    """Affiche les statistiques globales."""
    st.markdown("### 📊 Vue d'Ensemble")

    try:
        stats = api.get_stats_overview()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "📊 Total Transactions",
                f"{stats.get('total_transactions', 0):,}",
            )

        with col2:
            fraud_rate = stats.get("fraud_rate", 0)
            st.metric(
                "🚨 Taux de Fraude",
                f"{fraud_rate * 100:.3f}%",
                delta=f"{fraud_rate * 100:.3f}%",
                delta_color="inverse",
            )

        with col3:
            st.metric(
                "💰 Montant Moyen",
                format_currency(stats.get("avg_amount", 0)),
            )

        with col4:
            st.metric(
                "🔧 Type Principal",
                stats.get("most_common_type", "N/A"),
            )

    except Exception as e:
        st.error("❌ Erreur lors du chargement des statistiques")
        display_error_message(e)


def display_amount_distribution():
    """Affiche la distribution des montants."""
    st.markdown("### 💰 Distribution des Montants")

    try:
        distribution = api.get_amount_distribution()

        bins = distribution.get("bins", [])
        counts = distribution.get("counts", [])

        if bins and counts:
            # Créer un DataFrame
            df = pd.DataFrame({"Tranche": bins, "Nombre": counts})

            # Graphique en barres
            fig = px.bar(
                df,
                x="Tranche",
                y="Nombre",
                title="Distribution des Transactions par Tranche de Montant",
                labels={"Tranche": "Tranche de Montant (€)", "Nombre": "Nombre de Transactions"},
                color="Nombre",
                color_continuous_scale="Blues",
            )

            fig.update_layout(
                height=400,
                showlegend=False,
                xaxis_title="Tranche de Montant (€)",
                yaxis_title="Nombre de Transactions",
            )

            st.plotly_chart(fig, use_container_width=True)

            # Graphique en camembert
            col1, col2 = st.columns(2)

            with col1:
                fig_pie = px.pie(
                    df,
                    values="Nombre",
                    names="Tranche",
                    title="Répartition en Pourcentage",
                )
                fig_pie.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(fig_pie, use_container_width=True)

            with col2:
                # Tableau récapitulatif
                total_transactions = sum(counts)
                df["Pourcentage"] = df["Nombre"].apply(
                    lambda x: f"{(x / total_transactions * 100):.2f}%" if total_transactions > 0 else "0%"
                )
                st.dataframe(df, use_container_width=True, hide_index=True)

        else:
            st.info("ℹ️ Aucune donnée de distribution disponible")

    except Exception as e:
        st.error("❌ Erreur lors du chargement de la distribution")
        display_error_message(e)


def display_stats_by_type():
    """Affiche les statistiques par type de transaction."""
    st.markdown("### 🔧 Statistiques par Type de Transaction")

    try:
        stats = api.get_stats_by_type()

        if not stats:
            st.info("ℹ️ Aucune statistique par type disponible")
            return

        df = dict_to_dataframe(stats)

        # Graphique en barres groupées
        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                name="Nombre",
                x=df["type"],
                y=df["count"],
                text=df["count"],
                textposition="auto",
                marker_color="lightblue",
            )
        )

        fig.add_trace(
            go.Bar(
                name="Montant Moyen (€)",
                x=df["type"],
                y=df["avg_amount"],
                text=df["avg_amount"].apply(lambda x: f"{x:.2f}€"),
                textposition="auto",
                marker_color="lightcoral",
                yaxis="y2",
            )
        )

        fig.update_layout(
            title="Volume et Montant Moyen par Type",
            xaxis_title="Type de Transaction",
            yaxis_title="Nombre de Transactions",
            yaxis2=dict(
                title="Montant Moyen (€)",
                overlaying="y",
                side="right",
            ),
            height=400,
            barmode="group",
        )

        st.plotly_chart(fig, use_container_width=True)

        # Tableau détaillé
        st.markdown("#### 📋 Détails par Type")

        df_display = df.copy()
        df_display["avg_amount"] = df_display["avg_amount"].apply(
            lambda x: format_currency(x) if pd.notna(x) else "N/A"
        )
        df_display = df_display.rename(
            columns={
                "type": "Type",
                "count": "Nombre",
                "avg_amount": "Montant Moyen",
            }
        )

        st.dataframe(df_display, use_container_width=True, hide_index=True)

    except Exception as e:
        st.error("❌ Erreur lors du chargement des statistiques par type")
        display_error_message(e)


def display_daily_stats():
    """Affiche les statistiques journalières."""
    st.markdown("### 📅 Tendances Journalières")

    try:
        daily_stats = api.get_daily_stats()

        if not daily_stats:
            st.info("ℹ️ Aucune statistique journalière disponible")
            return

        df = dict_to_dataframe(daily_stats)

        # Conversion de la date
        df["date"] = pd.to_datetime(df["date"])

        # Graphique de tendance du volume
        fig_volume = px.line(
            df,
            x="date",
            y="volume",
            title="Volume Quotidien de Transactions",
            labels={"date": "Date", "volume": "Nombre de Transactions"},
            markers=True,
        )

        fig_volume.update_layout(
            height=400,
            xaxis_title="Date",
            yaxis_title="Nombre de Transactions",
        )

        st.plotly_chart(fig_volume, use_container_width=True)

        # Graphique de tendance du montant moyen
        fig_amount = px.line(
            df,
            x="date",
            y="avg_amount",
            title="Montant Moyen Quotidien",
            labels={"date": "Date", "avg_amount": "Montant Moyen (€)"},
            markers=True,
            color_discrete_sequence=["#FF4B4B"],
        )

        fig_amount.update_layout(
            height=400,
            xaxis_title="Date",
            yaxis_title="Montant Moyen (€)",
        )

        st.plotly_chart(fig_amount, use_container_width=True)

        # Statistiques récapitulatives
        col1, col2, col3 = st.columns(3)

        with col1:
            total_volume = df["volume"].sum()
            st.metric("📊 Volume Total", f"{total_volume:,}")

        with col2:
            avg_daily_volume = df["volume"].mean()
            st.metric("📈 Moyenne Quotidienne", f"{avg_daily_volume:.0f}")

        with col3:
            overall_avg_amount = df["avg_amount"].mean()
            st.metric("💰 Montant Moyen Global", format_currency(overall_avg_amount))

        # Tableau détaillé avec pagination
        with st.expander("📋 Voir les Données Détaillées"):
            # Limiter à 30 derniers jours par défaut
            df_display = df.tail(30).copy()

            df_display["date"] = df_display["date"].dt.strftime("%Y-%m-%d")
            df_display["avg_amount"] = df_display["avg_amount"].apply(
                lambda x: format_currency(x) if pd.notna(x) else "N/A"
            )

            df_display = df_display.rename(
                columns={
                    "date": "Date",
                    "volume": "Volume",
                    "avg_amount": "Montant Moyen",
                }
            )

            st.dataframe(df_display, use_container_width=True, hide_index=True)

    except Exception as e:
        st.error("❌ Erreur lors du chargement des statistiques journalières")
        display_error_message(e)


def display_combined_analysis():
    """Affiche une analyse combinée."""
    st.markdown("### 🔍 Analyse Combinée")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 💡 Insights Clés")

        try:
            # Récupérer les données nécessaires
            stats = api.get_stats_overview()
            stats_by_type = api.get_stats_by_type()

            # Calculs d'insights
            st.markdown("**Analyse du Volume:**")
            st.markdown(f"- Total de **{stats.get('total_transactions', 0):,}** transactions")
            st.markdown(f"- Montant moyen: **{format_currency(stats.get('avg_amount', 0))}**")

            if stats_by_type:
                df_types = dict_to_dataframe(stats_by_type)
                most_used = df_types.loc[df_types["count"].idxmax()]
                st.markdown(f"- Type le plus utilisé: **{most_used['type']}** ({most_used['count']:,} transactions)")

            st.markdown("**Indicateurs de Risque:**")
            fraud_rate = stats.get("fraud_rate", 0)
            st.markdown(f"- Taux de fraude: **{fraud_rate * 100:.3f}%**")

            if fraud_rate > 0.01:
                st.warning("⚠️ Taux de fraude élevé - surveillance recommandée")
            else:
                st.success("✅ Taux de fraude dans les normes")

        except Exception as e:
            st.error("Erreur lors de l'analyse")

    with col2:
        st.markdown("#### 📊 Répartition Visuelle")

        try:
            stats_by_type = api.get_stats_by_type()

            if stats_by_type:
                df = dict_to_dataframe(stats_by_type)

                # Graphique en anneau (donut chart)
                fig = px.pie(
                    df,
                    values="count",
                    names="type",
                    title="Répartition par Type",
                    hole=0.4,
                )

                fig.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(fig, use_container_width=True)

        except Exception:
            pass


# ==================== MAIN ====================

# Affichage des sections
display_overview_stats()

st.markdown("---")

# Onglets pour les différentes visualisations
tab1, tab2, tab3, tab4 = st.tabs(
    ["💰 Distribution Montants", "🔧 Par Type", "📅 Tendances", "🔍 Analyse Combinée"]
)

with tab1:
    display_amount_distribution()

with tab2:
    display_stats_by_type()

with tab3:
    display_daily_stats()

with tab4:
    display_combined_analysis()
