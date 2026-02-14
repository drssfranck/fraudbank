"""Configuration de l'application Streamlit."""

# URL de base de l'API FastAPI
API_BASE_URL = "https://projet-python-2-mba.onrender.com"

# Configuration de la page Streamlit
PAGE_CONFIG = {
    "page_title": "Banking Transaction Analytics",
    "page_icon": "💳",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# Configuration des graphiques
CHART_CONFIG = {
    "theme": "streamlit",
    "height": 400,
}

# Pagination par défaut
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 1000

# Timeouts pour les requêtes API (en secondes)
API_TIMEOUT = 30

# Couleurs du thème
COLORS = {
    "primary": "#FF4B4B",
    "secondary": "#0068C9",
    "success": "#09AB3B",
    "warning": "#FFA500",
    "danger": "#FF0000",
    "info": "#00C0F2",
}
