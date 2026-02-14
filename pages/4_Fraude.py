"""
Page de détection et prédiction de fraude.
Affiche les statistiques de fraude et permet la prédiction en temps réel.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from services.api_service import api
from utils.helpers import (
    dict_to_dataframe,
    display_error_message,
    format_currency,
    format_percentage,
)

st.set_page_config(page_title="Détection Fraude", page_icon="🚨", layout="wide")

# En-tête
st.title("🚨 Détection et Prédiction de Fraude")
st.markdown("Analysez les fraudes et prédisez le risque de nouvelles transactions")
st.markdown("---")


def display_fraud_summary():
    """Affiche le résumé global de la fraude."""
    st.markdown("### 📊 Résumé Global de la Fraude")

    try:
        summary = api.get_fraud_summary()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            total_frauds = summary.get("total_frauds", 0)
            st.metric(
                "🚨 Total Fraudes",
                f"{total_frauds:,}",
                help="Nombre total de fraudes détectées",
            )

        with col2:
            flagged = summary.get("flagged", 0)
            st.metric(
                "🚩 Transactions Signalées",
                f"{flagged:,}",
                help="Transactions marquées comme suspectes",
            )

        with col3:
            precision = summary.get("precision", 0)
            st.metric(
                "🎯 Précision",
                format_percentage(precision),
                help="Proportion de vrais positifs parmi les signalements",
            )

        with col4:
            recall = summary.get("recall", 0)
            st.metric(
                "📈 Rappel",
                format_percentage(recall),
                help="Proportion de fraudes détectées",
            )

        # Analyse de performance
        st.markdown("---")
        st.markdown("#### 🎯 Performance du Système de Détection")

        col1, col2 = st.columns(2)

        with col1:
            # Jauge de précision
            fig_precision = go.Figure(
                go.Indicator(
                    mode="gauge+number+delta",
                    value=precision * 100,
                    title={"text": "Précision (%)"},
                    delta={"reference": 80},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "darkblue"},
                        "steps": [
                            {"range": [0, 50], "color": "lightgray"},
                            {"range": [50, 75], "color": "gray"},
                            {"range": [75, 100], "color": "lightblue"},
                        ],
                        "threshold": {
                            "line": {"color": "red", "width": 4},
                            "thickness": 0.75,
                            "value": 90,
                        },
                    },
                )
            )
            st.plotly_chart(fig_precision, use_container_width=True)

        with col2:
            # Jauge de rappel
            fig_recall = go.Figure(
                go.Indicator(
                    mode="gauge+number+delta",
                    value=recall * 100,
                    title={"text": "Rappel (%)"},
                    delta={"reference": 80},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "darkgreen"},
                        "steps": [
                            {"range": [0, 50], "color": "lightgray"},
                            {"range": [50, 75], "color": "gray"},
                            {"range": [75, 100], "color": "lightgreen"},
                        ],
                        "threshold": {
                            "line": {"color": "red", "width": 4},
                            "thickness": 0.75,
                            "value": 90,
                        },
                    },
                )
            )
            st.plotly_chart(fig_recall, use_container_width=True)

    except Exception as e:
        st.error("❌ Erreur lors du chargement du résumé de fraude")
        display_error_message(e)


def display_fraud_by_type():
    """Affiche le taux de fraude par type de transaction."""
    st.markdown("### 🔧 Taux de Fraude par Type de Transaction")

    try:
        fraud_by_type = api.get_fraud_by_type()

        if not fraud_by_type:
            st.info("ℹ️ Aucune donnée disponible")
            return

        df = dict_to_dataframe(fraud_by_type)

        # Graphique en barres
        fig = px.bar(
            df,
            x="type",
            y="fraud_rate",
            title="Taux de Fraude par Type",
            labels={"type": "Type de Transaction", "fraud_rate": "Taux de Fraude"},
            color="fraud_rate",
            color_continuous_scale="Reds",
            text=df["fraud_rate"].apply(lambda x: f"{x * 100:.2f}%"),
        )

        fig.update_layout(
            height=400,
            xaxis_title="Type de Transaction",
            yaxis_title="Taux de Fraude",
            showlegend=False,
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(fig, use_container_width=True)

        # Tableau détaillé
        st.markdown("#### 📋 Détails par Type")

        df_display = df.copy()
        df_display["fraud_rate"] = df_display["fraud_rate"].apply(lambda x: format_percentage(x))
        df_display["total_transactions"] = df_display["total_transactions"].apply(lambda x: f"{x:,}")

        df_display = df_display.rename(
            columns={
                "type": "Type",
                "fraud_rate": "Taux de Fraude",
                "total_transactions": "Total Transactions",
            }
        )

        st.dataframe(df_display, use_container_width=True, hide_index=True)

        # Analyse des types à risque
        st.markdown("---")
        st.markdown("#### ⚠️ Types à Risque Élevé")

        # Identifier les types avec taux de fraude > 0.01 (1%)
        high_risk = df[df["fraud_rate"] > 0.01]

        if not high_risk.empty:
            for _, row in high_risk.iterrows():
                st.warning(
                    f"🚨 **{row['type']}**: Taux de fraude de {row['fraud_rate'] * 100:.2f}% "
                    f"({row['total_transactions']:,} transactions)"
                )
        else:
            st.success("✅ Aucun type de transaction à risque élevé détecté")

    except Exception as e:
        st.error("❌ Erreur lors du chargement des fraudes par type")
        display_error_message(e)


def display_fraud_prediction():
    """Interface de prédiction de fraude en temps réel."""
    st.markdown("### 🔮 Prédiction de Fraude en Temps Réel")
    st.markdown("Testez le modèle de détection sur une transaction personnalisée")

    with st.form("fraud_prediction_form"):
        col1, col2 = st.columns(2)

        with col1:
            transaction_type = st.selectbox(
                "Type de Transaction",
                options=["TRANSFER", "CASH_OUT", "PAYMENT", "CASH_IN", "DEBIT"],
                help="Type de la transaction",
            )

            amount = st.number_input(
                "Montant (€)",
                min_value=0.0,
                value=100.0,
                step=10.0,
                help="Montant de la transaction",
            )

            old_balance_orig = st.number_input(
                "Ancien Solde Émetteur (€)",
                min_value=0.0,
                value=1000.0,
                step=100.0,
                help="Solde initial de l'émetteur",
            )

        with col2:
            new_balance_orig = st.number_input(
                "Nouveau Solde Émetteur (€)",
                min_value=0.0,
                value=900.0,
                step=100.0,
                help="Nouveau solde de l'émetteur après transaction",
            )

            old_balance_dest = st.number_input(
                "Ancien Solde Destinataire (€)",
                min_value=0.0,
                value=500.0,
                step=100.0,
                help="Solde initial du destinataire",
            )

            new_balance_dest = st.number_input(
                "Nouveau Solde Destinataire (€)",
                min_value=0.0,
                value=600.0,
                step=100.0,
                help="Nouveau solde du destinataire après transaction",
            )

        submit_button = st.form_submit_button("🔍 Analyser la Transaction", type="primary")

    if submit_button:
        # Préparer les données pour l'API
        transaction_data = {
            "type": transaction_type,
            "amount": amount,
            "oldbalanceOrg": old_balance_orig,
            "newbalanceOrig": new_balance_orig,
            "oldbalanceDest": old_balance_dest,
            "newbalanceDest": new_balance_dest,
        }

        try:
            # Appel à l'API de prédiction
            result = api.predict_fraud(transaction_data)

            is_fraud = result.get("isFraud", False)
            probability = result.get("probability", 0)

            st.markdown("---")
            st.markdown("### 📊 Résultat de l'Analyse")

            col1, col2, col3 = st.columns(3)

            with col1:
                if is_fraud:
                    st.error("🚨 **TRANSACTION SUSPECTE**")
                else:
                    st.success("✅ **TRANSACTION LÉGITIME**")

            with col2:
                st.metric(
                    "📈 Probabilité de Fraude",
                    f"{probability * 100:.1f}%",
                )

            with col3:
                risk_level = "ÉLEVÉ" if probability > 0.7 else "MOYEN" if probability > 0.3 else "FAIBLE"
                risk_color = "🔴" if probability > 0.7 else "🟡" if probability > 0.3 else "🟢"
                st.metric(
                    "⚠️ Niveau de Risque",
                    f"{risk_color} {risk_level}",
                )

            # Jauge de probabilité
            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=probability * 100,
                    title={"text": "Probabilité de Fraude (%)"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "darkred"},
                        "steps": [
                            {"range": [0, 30], "color": "lightgreen"},
                            {"range": [30, 70], "color": "yellow"},
                            {"range": [70, 100], "color": "lightcoral"},
                        ],
                        "threshold": {
                            "line": {"color": "red", "width": 4},
                            "thickness": 0.75,
                            "value": 50,
                        },
                    },
                )
            )

            st.plotly_chart(fig, use_container_width=True)

            # Détails de l'analyse
            with st.expander("📋 Détails de l'Analyse"):
                st.json(
                    {
                        "Transaction": transaction_data,
                        "Résultat": {
                            "Frauduleuse": is_fraud,
                            "Probabilité": f"{probability * 100:.2f}%",
                            "Niveau de Risque": risk_level,
                        },
                    }
                )

            # Recommandations
            st.markdown("---")
            st.markdown("### 💡 Recommandations")

            if is_fraud:
                st.warning(
                    """
                    **Actions recommandées:**
                    - 🔍 Vérification manuelle requise
                    - 📞 Contacter le client pour confirmation
                    - 🚫 Bloquer temporairement la transaction
                    - 📝 Documenter l'incident
                    """
                )
            else:
                st.info(
                    """
                    **Transaction approuvée:**
                    - ✅ Aucune action requise
                    - 📊 Continuer la surveillance normale
                    """
                )

        except Exception as e:
            st.error("❌ Erreur lors de la prédiction")
            display_error_message(e)


# ==================== MAIN ====================

# Onglets principaux
tab1, tab2, tab3 = st.tabs(["📊 Résumé Global", "🔧 Fraude par Type", "🔮 Prédiction"])

with tab1:
    display_fraud_summary()

with tab2:
    display_fraud_by_type()

with tab3:
    display_fraud_prediction()
