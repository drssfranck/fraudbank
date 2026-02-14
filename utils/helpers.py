"""Utilitaires pour le formatage et la manipulation de données."""

import pandas as pd
from typing import Any, Dict, List
import streamlit as st
from datetime import datetime


def format_currency(amount: float) -> str:
    """
    Formate un montant en devise.

    Args:
        amount: Montant à formater

    Returns:
        Montant formaté avec le symbole €
    """
    return f"{amount:,.2f} €"


def format_percentage(value: float) -> str:
    """
    Formate un nombre en pourcentage.

    Args:
        value: Valeur à formater (0.5 = 50%)

    Returns:
        Valeur formatée en pourcentage
    """
    return f"{value * 100:.2f}%"


def format_date(date_str: str) -> str:
    """
    Formate une date ISO en format lisible.

    Args:
        date_str: Date au format ISO

    Returns:
        Date formatée (ex: 15 Jan 2024)
    """
    try:
        date_obj = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return date_obj.strftime("%d %b %Y")
    except:
        return date_str


def dict_to_dataframe(data: List[Dict[str, Any]]) -> pd.DataFrame:
    """
    Convertit une liste de dictionnaires en DataFrame pandas.

    Args:
        data: Liste de dictionnaires

    Returns:
        DataFrame pandas
    """
    if not data:
        return pd.DataFrame()
    return pd.DataFrame(data)


def display_metric_card(label: str, value: Any, delta: Any = None, help_text: str = None):
    """
    Affiche une carte de métrique stylisée.

    Args:
        label: Label de la métrique
        value: Valeur à afficher
        delta: Variation (optionnel)
        help_text: Texte d'aide (optionnel)
    """
    st.metric(label=label, value=value, delta=delta, help=help_text)


def safe_get(data: Dict, *keys, default=None):
    """
    Récupère une valeur imbriquée dans un dictionnaire de manière sûre.

    Args:
        data: Dictionnaire source
        *keys: Clés à parcourir
        default: Valeur par défaut si clé absente

    Returns:
        Valeur trouvée ou valeur par défaut
    """
    for key in keys:
        try:
            data = data[key]
        except (KeyError, TypeError, IndexError):
            return default
    return data


def export_to_csv(df: pd.DataFrame, filename: str = "export.csv"):
    """
    Génère un bouton de téléchargement CSV.

    Args:
        df: DataFrame à exporter
        filename: Nom du fichier de sortie
    """
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Télécharger CSV",
        data=csv,
        file_name=filename,
        mime="text/csv",
    )


def create_pagination(total: int, page_size: int, key: str = "page"):
    """
    Crée des contrôles de pagination.

    Args:
        total: Nombre total d'éléments
        page_size: Nombre d'éléments par page
        key: Clé unique pour le widget

    Returns:
        Tuple (offset, current_page, total_pages)
    """
    total_pages = max(1, (total + page_size - 1) // page_size)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col1:
        if st.button("⬅️ Précédent", key=f"{key}_prev", disabled=st.session_state.get(f"{key}_num", 1) <= 1):
            st.session_state[f"{key}_num"] = max(1, st.session_state.get(f"{key}_num", 1) - 1)

    with col2:
        current_page = st.number_input(
            f"Page (1-{total_pages})",
            min_value=1,
            max_value=total_pages,
            value=st.session_state.get(f"{key}_num", 1),
            key=f"{key}_input",
        )
        st.session_state[f"{key}_num"] = current_page

    with col3:
        if st.button("Suivant ➡️", key=f"{key}_next", disabled=current_page >= total_pages):
            st.session_state[f"{key}_num"] = min(total_pages, current_page + 1)

    offset = (current_page - 1) * page_size

    st.caption(f"📊 Affichage de {min(offset + 1, total)} à {min(offset + page_size, total)} sur {total} éléments")

    return offset, current_page, total_pages


def display_error_message(error: Exception):
    """
    Affiche un message d'erreur formaté.

    Args:
        error: Exception à afficher
    """
    st.error(f"❌ Erreur: {str(error)}")


def display_success_message(message: str):
    """
    Affiche un message de succès.

    Args:
        message: Message à afficher
    """
    st.success(f"✅ {message}")


def display_info_message(message: str):
    """
    Affiche un message d'information.

    Args:
        message: Message à afficher
    """
    st.info(f"ℹ️ {message}")


def display_warning_message(message: str):
    """
    Affiche un message d'avertissement.

    Args:
        message: Message à afficher
    """
    st.warning(f"⚠️ {message}")


def style_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Applique un style au DataFrame pour améliorer la lisibilité.

    Args:
        df: DataFrame à styler

    Returns:
        DataFrame stylé
    """
    # Formate les colonnes de montant si elles existent
    if "amount" in df.columns:
        df["amount"] = df["amount"].apply(lambda x: format_currency(x) if pd.notna(x) else "N/A")

    if "total_spent" in df.columns:
        df["total_spent"] = df["total_spent"].apply(lambda x: format_currency(x) if pd.notna(x) else "N/A")

    # Formate les colonnes de date
    date_columns = [col for col in df.columns if "date" in col.lower()]
    for col in date_columns:
        df[col] = df[col].apply(lambda x: format_date(str(x)) if pd.notna(x) else "N/A")

    return df


def get_color_by_status(status: str) -> str:
    """
    Retourne une couleur en fonction du statut.

    Args:
        status: Statut à évaluer

    Returns:
        Code couleur hexadécimal
    """
    color_map = {
        "ok": "#09AB3B",
        "degraded": "#FFA500",
        "error": "#FF0000",
        "warning": "#FFA500",
        "success": "#09AB3B",
    }
    return color_map.get(status.lower(), "#808080")
