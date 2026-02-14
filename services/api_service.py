"""Service de communication avec l'API FastAPI."""

import requests
from typing import Dict, List, Any, Optional
import streamlit as st
from config.settings import API_BASE_URL, API_TIMEOUT


class APIService:
    """Service pour communiquer avec l'API FastAPI."""

    def __init__(self, base_url: str = API_BASE_URL):
        """
        Initialise le service API.

        Args:
            base_url: URL de base de l'API
        """
        self.base_url = base_url.rstrip("/")

    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict] = None,
        json_data: Optional[Dict] = None,
    ) -> Dict[str, Any]:
        """
        Effectue une requête HTTP vers l'API.

        Args:
            method: Méthode HTTP (GET, POST, DELETE)
            endpoint: Endpoint de l'API
            params: Paramètres de requête (query params)
            json_data: Données JSON à envoyer (pour POST)

        Returns:
            Réponse JSON de l'API

        Raises:
            requests.exceptions.RequestException: En cas d'erreur réseau
        """
        url = f"{self.base_url}{endpoint}"

        try:
            response = requests.request(
                method=method,
                url=url,
                params=params,
                json=json_data,
                timeout=API_TIMEOUT,
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.Timeout:
            st.error("⏱️ La requête a expiré. L'API met trop de temps à répondre.")
            raise

        except requests.exceptions.ConnectionError:
            st.error("🔌 Impossible de se connecter à l'API. Vérifiez votre connexion.")
            raise

        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                st.error("❌ Ressource non trouvée")
            elif response.status_code == 500:
                st.error("⚠️ Erreur serveur interne")
            else:
                st.error(f"⚠️ Erreur HTTP {response.status_code}: {str(e)}")
            raise

        except Exception as e:
            st.error(f"❌ Erreur inattendue: {str(e)}")
            raise

    # ==================== ROOT ====================

    def get_root_info(self) -> Dict[str, Any]:
        """Récupère les informations de base de l'API."""
        return self._make_request("GET", "/")

    # ==================== SYSTEM ====================

    def get_health(self) -> Dict[str, Any]:
        """Récupère l'état de santé du système."""
        return self._make_request("GET", "/api/system/health")

    def get_metadata(self) -> Dict[str, Any]:
        """Récupère les métadonnées du système."""
        return self._make_request("GET", "/api/system/metadata")

    # ==================== TRANSACTIONS ====================

    def get_transactions(
        self,
        limit: int = 100,
        offset: int = 0,
        client_id: Optional[int] = None,
        min_amount: Optional[float] = None,
        max_amount: Optional[float] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Récupère la liste des transactions avec filtres.

        Args:
            limit: Nombre maximum de résultats
            offset: Position de départ
            client_id: Filtrer par ID client
            min_amount: Montant minimum
            max_amount: Montant maximum
            start_date: Date de début (ISO format)
            end_date: Date de fin (ISO format)

        Returns:
            Dict contenant total, offset, limit et data
        """
        params = {"limit": limit, "offset": offset}

        if client_id is not None:
            params["client_id"] = client_id
        if min_amount is not None:
            params["min_amount"] = min_amount
        if max_amount is not None:
            params["max_amount"] = max_amount
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date

        return self._make_request("GET", "/api/transactions", params=params)

    def get_transaction_by_id(self, transaction_id: int) -> Dict[str, Any]:
        """Récupère une transaction par son ID."""
        return self._make_request("GET", f"/api/transactions/{transaction_id}")

    def get_transaction_types(self) -> Dict[str, List[str]]:
        """Récupère la liste des types de transactions."""
        return self._make_request("GET", "/api/transactions/types")

    def get_recent_transactions(self, n: int = 10) -> Dict[str, Any]:
        """Récupère les N transactions les plus récentes."""
        return self._make_request("GET", "/api/transactions/recent", params={"n": n})

    def get_transactions_by_customer(
        self, customer_id: int, limit: int = 100, offset: int = 0
    ) -> Dict[str, Any]:
        """Récupère les transactions émises par un client."""
        return self._make_request(
            "GET",
            f"/api/transactions/by-customer/{customer_id}",
            params={"limit": limit, "offset": offset},
        )

    def get_transactions_to_customer(
        self, customer_id: int, limit: int = 100, offset: int = 0
    ) -> Dict[str, Any]:
        """Récupère les transactions reçues par un client."""
        return self._make_request(
            "GET",
            f"/api/transactions/to-customer/{customer_id}",
            params={"limit": limit, "offset": offset},
        )

    def search_transactions(self, search_query: Dict[str, Any]) -> Dict[str, Any]:
        """Recherche avancée de transactions."""
        return self._make_request("POST", "/api/transactions/search", json_data=search_query)

    def delete_transaction(self, transaction_id: int) -> Dict[str, Any]:
        """Supprime une transaction (mode test)."""
        return self._make_request("DELETE", f"/api/transactions/{transaction_id}")

    # ==================== CLIENTS ====================

    def get_client_cards(self, client_id: int) -> List[Dict[str, Any]]:
        """Récupère les informations d'un client."""
        return self._make_request("GET", f"/api/client/{client_id}")

    def get_top_customers(self, n: int = 10) -> List[Dict[str, Any]]:
        """Récupère les top clients par volume de dépenses."""
        return self._make_request("GET", "/api/customers/top", params={"n": n})

    def list_customers(self, page: int = 1, limit: int = 20) -> Dict[str, Any]:
        """Récupère la liste paginée des clients."""
        return self._make_request(
            "GET", "/api/customers", params={"page": page, "limit": limit}
        )

    # ==================== STATISTICS ====================

    def get_stats_overview(self) -> Dict[str, Any]:
        """Récupère les statistiques globales."""
        return self._make_request("GET", "/api/stats/overview")

    def get_amount_distribution(self) -> Dict[str, Any]:
        """Récupère la distribution des montants."""
        return self._make_request("GET", "/api/stats/amount-distribution")

    def get_stats_by_type(self) -> List[Dict[str, Any]]:
        """Récupère les statistiques par type de transaction."""
        return self._make_request("GET", "/api/stats/by-type")

    def get_daily_stats(self) -> List[Dict[str, Any]]:
        """Récupère les statistiques journalières."""
        return self._make_request("GET", "/api/stats/daily")

    # ==================== FRAUD ====================

    def get_fraud_summary(self) -> Dict[str, Any]:
        """Récupère le résumé global de la fraude."""
        return self._make_request("GET", "/api/fraud/summary")

    def get_fraud_by_type(self) -> List[Dict[str, Any]]:
        """Récupère le taux de fraude par type de transaction."""
        return self._make_request("GET", "/api/fraud/by-type")

    def predict_fraud(self, transaction_data: Dict[str, Any]) -> Dict[str, Any]:
        """Prédit la fraude pour une transaction."""
        return self._make_request("POST", "/api/fraud/predict", json_data=transaction_data)


# Instance globale du service API
api = APIService()
