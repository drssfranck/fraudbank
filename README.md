# 🏦 Banking Transaction Analytics - Application Streamlit

Application web interactive pour l'analyse et la visualisation des transactions bancaires via l'API FastAPI.

## 📋 Table des Matières

- [Fonctionnalités](#fonctionnalités)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Structure du Projet](#structure-du-projet)
- [Pages Disponibles](#pages-disponibles)

## ✨ Fonctionnalités

### 🏠 Dashboard Principal
- Vue d'ensemble des statistiques globales
- KPIs en temps réel (transactions, fraude, montants)
- Navigation rapide vers toutes les sections
- État de santé du système

### 📊 Gestion des Transactions
- Liste paginée avec filtres avancés
- Recherche par ID, client, montant, date
- Export CSV des données
- Transactions récentes
- Détails complets de chaque transaction

### 👥 Gestion des Clients
- Top clients par volume de dépenses
- Profils détaillés avec informations financières
- Historique des transactions (émises et reçues)
- Liste paginée de tous les clients
- Graphiques de visualisation

### 📈 Analytics & Statistiques
- Distribution des montants avec graphiques interactifs
- Statistiques par type de transaction
- Tendances journalières
- Analyse combinée avec insights
- Graphiques Plotly interactifs

### 🚨 Détection de Fraude
- Résumé global avec métriques de performance
- Taux de fraude par type de transaction
- Prédiction en temps réel
- Jauges de précision et rappel
- Recommandations automatiques

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation des dépendances

```bash
# Cloner ou télécharger le projet
cd banking-analytics-streamlit

# Installer les dépendances
pip install -r requirements.txt
```

## ⚙️ Configuration

### URL de l'API

L'URL de base de l'API est configurée dans `config/settings.py` :

```python
API_BASE_URL = "https://projet-python-2-mba.onrender.com"
```

Pour utiliser une API différente, modifiez cette valeur.

### Paramètres personnalisables

Dans `config/settings.py`, vous pouvez ajuster :
- `DEFAULT_PAGE_SIZE` : Taille de page par défaut (50)
- `MAX_PAGE_SIZE` : Taille maximale de page (1000)
- `API_TIMEOUT` : Timeout des requêtes API (30 secondes)
- `COLORS` : Palette de couleurs du thème

## 🎯 Utilisation

### Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse `http://localhost:8501`

### Navigation

L'application est organisée en plusieurs pages :

1. **🏠 Accueil** (`app.py`)
   - Dashboard principal
   - Vue d'ensemble des statistiques
   - Accès rapide aux fonctionnalités

2. **📊 Transactions** (`pages/1_📊_Transactions.py`)
   - Recherche et filtrage avancés
   - Transactions récentes
   - Export de données

3. **👥 Clients** (`pages/2_👥_Clients.py`)
   - Top clients
   - Profils détaillés
   - Historique complet

4. **📈 Analytics** (`pages/3_📈_Analytics.py`)
   - Visualisations interactives
   - Graphiques et statistiques
   - Analyse des tendances

5. **🚨 Fraude** (`pages/4_🚨_Fraude.py`)
   - Détection et prédiction
   - Métriques de performance
   - Analyse par type

## 📁 Structure du Projet

```
banking-analytics-streamlit/
│
├── app.py                          # Point d'entrée principal
│
├── config/
│   └── settings.py                 # Configuration globale
│
├── services/
│   └── api_service.py              # Service API (requêtes HTTP)
│
├── utils/
│   └── helpers.py                  # Fonctions utilitaires
│
├── pages/
│   ├── 1_📊_Transactions.py        # Page transactions
│   ├── 2_👥_Clients.py             # Page clients
│   ├── 3_📈_Analytics.py           # Page analytics
│   └── 4_🚨_Fraude.py              # Page détection fraude
│
├── requirements.txt                # Dépendances Python
└── README.md                       # Documentation
```

## 📄 Pages Disponibles

### 1. Dashboard (Accueil)

**Fonctionnalités :**
- Statistiques globales en temps réel
- État de santé du système
- Navigation rapide
- Informations sur l'équipe

**KPIs affichés :**
- Total transactions
- Taux de fraude
- Montant moyen
- Type principal

### 2. Transactions

**Filtres disponibles :**
- ID Client
- Montant (min/max)
- Date (début/fin)
- Pagination personnalisable

**Actions :**
- Recherche avancée
- Export CSV
- Détails par ID
- Transactions récentes

### 3. Clients

**Sections :**
- **Top Clients** : Classement par dépenses
- **Recherche** : Profil détaillé par ID
- **Liste** : Tous les clients paginés

**Informations affichées :**
- Données personnelles (âge, genre)
- Informations financières (revenus, crédit)
- Historique des transactions

### 4. Analytics

**Visualisations :**
- Distribution des montants (barres + camembert)
- Statistiques par type (barres groupées)
- Tendances journalières (courbes)
- Analyse combinée

**Graphiques interactifs :**
- Zoom, pan, export image
- Hover pour détails
- Couleurs personnalisées

### 5. Détection de Fraude

**Métriques :**
- Précision et rappel
- Taux par type
- Volume de fraudes

**Prédiction en temps réel :**
- Formulaire interactif
- Jauge de probabilité
- Recommandations automatiques
- Niveau de risque (faible/moyen/élevé)

## 🛠️ Technologies Utilisées

- **Streamlit** : Framework web interactif
- **Pandas** : Manipulation de données
- **Plotly** : Graphiques interactifs
- **Requests** : Communication API
- **Python 3.8+** : Langage de programmation

## 📊 API Endpoints Utilisés

L'application consomme les endpoints suivants de l'API FastAPI :

**System :**
- `GET /` : Informations de base
- `GET /api/system/health` : État de santé
- `GET /api/system/metadata` : Métadonnées

**Transactions :**
- `GET /api/transactions` : Liste avec filtres
- `GET /api/transactions/{id}` : Transaction par ID
- `GET /api/transactions/types` : Types disponibles
- `GET /api/transactions/recent` : Transactions récentes
- `GET /api/transactions/by-customer/{id}` : Par client émetteur
- `GET /api/transactions/to-customer/{id}` : Par client destinataire

**Clients :**
- `GET /api/client/{id}` : Informations client
- `GET /api/customers/top` : Top clients
- `GET /api/customers` : Liste paginée

**Statistiques :**
- `GET /api/stats/overview` : Vue d'ensemble
- `GET /api/stats/amount-distribution` : Distribution
- `GET /api/stats/by-type` : Par type
- `GET /api/stats/daily` : Statistiques journalières

**Fraude :**
- `GET /api/fraud/summary` : Résumé global
- `GET /api/fraud/by-type` : Taux par type
- `POST /api/fraud/predict` : Prédiction

## 🎨 Personnalisation

### Modifier les couleurs

Dans `config/settings.py`, ajustez le dictionnaire `COLORS` :

```python
COLORS = {
    "primary": "#FF4B4B",      # Rouge Streamlit
    "secondary": "#0068C9",    # Bleu
    "success": "#09AB3B",      # Vert
    "warning": "#FFA500",      # Orange
    "danger": "#FF0000",       # Rouge vif
    "info": "#00C0F2",        # Cyan
}
```

### Modifier le thème

Dans `app.py`, personnalisez le CSS dans la section `st.markdown()`.

## 🐛 Gestion des Erreurs

L'application gère automatiquement :
- **Timeouts** : Délai d'attente dépassé
- **Erreurs réseau** : Connexion impossible
- **Erreurs HTTP** : 404, 500, etc.
- **Données manquantes** : Affichage de messages appropriés

Les erreurs sont affichées avec des messages clairs et des suggestions.

## 📝 Notes Importantes

1. **Performance** : Pour de grandes quantités de données, utilisez la pagination
2. **Cache** : Streamlit met en cache certaines requêtes pour améliorer les performances
3. **Actualisation** : Utilisez les boutons "Charger" ou "Rafraîchir" pour mettre à jour les données
4. **Export** : Les CSV sont encodés en UTF-8 pour compatibilité Excel

## 🤝 Contribution

Pour contribuer au projet :
1. Fork le repository
2. Créez une branche (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Committez vos changements (`git commit -m 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrez une Pull Request

## 📧 Support

Pour toute question ou problème :
- Vérifiez que l'API est accessible
- Consultez les logs de l'application
- Vérifiez la configuration dans `config/settings.py`

## 📜 Licence

Projet développé dans le cadre du MBA - Banking Analytics

---

**Développé par l'équipe Franck MBE**
