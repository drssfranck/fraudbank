# 🚀 Guide de Démarrage Rapide

## Installation en 3 étapes

### 1️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2️⃣ Lancer l'application

```bash
streamlit run app.py
```

### 3️⃣ Ouvrir dans le navigateur

L'application s'ouvrira automatiquement à : **http://localhost:8501**

---

## 🎯 Navigation Rapide

### Page d'Accueil (Dashboard)
- Vue d'ensemble des statistiques
- État de santé du système
- Navigation vers toutes les sections

### Pages Disponibles

1. **📊 Transactions**
   - Recherche avancée avec filtres
   - Export CSV
   - Transactions récentes

2. **👥 Clients**
   - Top clients par dépenses
   - Profils détaillés
   - Historique des transactions

3. **📈 Analytics**
   - Distribution des montants
   - Statistiques par type
   - Tendances journalières

4. **🚨 Détection Fraude**
   - Résumé global
   - Prédiction en temps réel
   - Métriques de performance

---

## ⚙️ Configuration

### Changer l'URL de l'API

Modifiez dans `config/settings.py` :

```python
API_BASE_URL = "https://projet-python-2-mba.onrender.com/"
```

---

## 🎨 Fonctionnalités Principales

### Filtres et Recherche
- ✅ Filtrage par client, montant, date
- ✅ Pagination personnalisable
- ✅ Recherche par ID

### Visualisations
- ✅ Graphiques interactifs Plotly
- ✅ KPIs en temps réel
- ✅ Tableaux dynamiques

### Export de Données
- ✅ Export CSV avec un clic
- ✅ Données formatées
- ✅ Compatible Excel

### Détection de Fraude
- ✅ Prédiction en temps réel
- ✅ Analyse par type
- ✅ Recommandations automatiques

---

## 📊 Exemples d'Utilisation

### 1. Voir les top clients

1. Aller sur la page **👥 Clients**
2. Onglet **🏆 Top Clients**
3. Choisir le nombre de clients
4. Cliquer sur "Charger Top Clients"

### 2. Filtrer les transactions

1. Aller sur la page **📊 Transactions**
2. Ouvrir "Filtres Avancés"
3. Définir vos critères (montant, date, etc.)
4. Cliquer sur "Rechercher"

### 3. Prédire une fraude

1. Aller sur la page **🚨 Fraude**
2. Onglet **🔮 Prédiction**
3. Remplir le formulaire
4. Cliquer sur "Analyser la Transaction"

### 4. Exporter des données

1. Sur n'importe quelle page avec un tableau
2. Chercher le bouton **📥 Télécharger CSV**
3. Cliquer pour télécharger

---

## 🐛 Résolution de Problèmes

### L'application ne se lance pas

```bash
# Vérifier l'installation de Streamlit
pip install streamlit --upgrade

# Relancer
streamlit run app.py
```

### Erreur de connexion à l'API

1. Vérifier que l'API est accessible : https://projet-python-2-mba.onrender.com
2. Vérifier votre connexion Internet
3. Vérifier l'URL dans `config/settings.py`

### Les graphiques ne s'affichent pas

```bash
# Réinstaller Plotly
pip install plotly --upgrade
```

---

## 💡 Astuces

1. **Actualisation** : Utilisez les boutons de chargement pour rafraîchir les données
2. **Performance** : Limitez la taille de page pour des temps de chargement rapides
3. **Navigation** : Utilisez la barre latérale pour naviguer rapidement
4. **Export** : Les CSV sont formatés pour Excel (séparateur virgule, UTF-8)

---

## 📞 Support

Pour toute question :
1. Consultez le README complet
2. Vérifiez la configuration
3. Consultez les logs de l'application

---

**Bon usage ! 🎉**
