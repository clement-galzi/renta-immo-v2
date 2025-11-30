# Calculateur de Rentabilité Immobilière 🏠

Application Python pour analyser la rentabilité d'investissements immobiliers locatifs.

## 📋 Description

Cette application permet d'évaluer si un investissement immobilier est **auto-financé**, c'est-à-dire si les loyers couvrent toutes les dépenses (mensualité de prêt, charges, taxes).

### Fonctionnalités

✅ Calcul de la mensualité de prêt (financement à 100%)  
✅ Estimation des charges mensuelles (électricité, eau, ménage, travaux)  
✅ Analyse de rentabilité complète  
✅ Comparaison avec le prix moyen du marché  
✅ Notification pour les bonnes opportunités  

## 🚀 Installation

Aucune dépendance externe requise ! L'application utilise uniquement la bibliothèque standard Python.

**Prérequis :** Python 3.6 ou supérieur

```bash
# Cloner ou télécharger le projet
cd projet-immo

# Lancer l'application
python main.py
```

## 📁 Structure du Projet

```
projet-immo/
│
├── main.py                          # Point d'entrée de l'application
│
└── modules/
    ├── __init__.py                  # Initialisation du package
    ├── user_input.py                # Collecte et validation des données
    ├── loan_calculator.py           # Calcul du prêt immobilier
    ├── charges_calculator.py        # Estimation des charges
    ├── profitability_analyzer.py    # Analyse de rentabilité
    └── notifier.py                  # Affichage des résultats
```

## 💡 Utilisation

Lancez l'application et suivez les instructions :

```bash
python main.py
```

Vous devrez saisir :
- **Prix d'achat** du bien (€)
- **Surface** du bien (m²)
- **Prix moyen au m²** de la ville/quartier (€/m²)
- **Taxe foncière annuelle** (€)
- **Loyer mensuel estimé** (€)
- **Durée du prêt** (15 ou 20 ans)
- **Taux d'intérêt** annuel du prêt (%)

L'application calculera automatiquement :
- La mensualité du prêt
- Les charges mensuelles estimées
- Le cash-flow mensuel
- Si l'investissement est auto-financé

## 📊 Exemple de Résultat

```
============================================================
  📈 ANALYSE DE RENTABILITÉ
============================================================

🏠 Prix au m² du bien : 4,000.00 €/m²
📍 Prix moyen marché  : 4,500.00 €/m²
✅ Le bien est MOINS CHER que la moyenne du marché
   Différence : -500.00 €/m² (11.1%)

💵 Dépenses mensuelles totales : 1,250.00 €
💰 Cash-flow mensuel           : 150.00 €
📊 Taux de couverture          : 112.0%

------------------------------------------------------------

🎉 ✅ INVESTISSEMENT AUTO-FINANCÉ !
   Le loyer couvre toutes les dépenses avec un surplus de 150.00 €/mois
============================================================
```

## 🔧 Modules

### `user_input.py`
Gère la collecte et la validation des données utilisateur avec des contrôles de saisie robustes.

### `loan_calculator.py`
Calcule la mensualité du prêt selon la formule standard :
```
M = P × (r × (1 + r)^n) / ((1 + r)^n - 1)
```

### `charges_calculator.py`
Estime les charges mensuelles :
- Électricité, eau, ménage (proportionnel à la surface)
- Provision pour travaux (1% du prix d'achat par an)

### `profitability_analyzer.py`
Détermine si l'investissement est rentable en comparant :
- Prix du bien vs prix moyen du marché
- Loyers vs dépenses totales (prêt + charges + taxes)

### `notifier.py`
Affiche les résultats détaillés et envoie une notification pour les bonnes opportunités.

## 🎯 Critères d'Auto-Financement

Un investissement est considéré **auto-financé** si :

```
Loyer mensuel ≥ Mensualité prêt + Charges + Taxe foncière mensuelle
```

## 🔮 Évolutions Futures

- [ ] Intégration API Jinka pour récupération automatique des annonces
- [ ] Intégration API Cadastre pour prix moyens au m²
- [ ] Calcul automatique de la taxe foncière
- [ ] Envoi d'emails/notifications push
- [ ] Interface web
- [ ] Base de données pour historique des analyses

## 📝 Notes

- **Financement à 100%** : Le capital emprunté correspond au prix d'achat total
- **Charges estimées** : Basées sur des moyennes, à ajuster selon le bien réel
- **Provision travaux** : 1% du prix d'achat par an (règle courante en gestion locative)

## 👨‍💻 Auteur

Développé avec ❤️ pour faciliter l'analyse d'investissements immobiliers locatifs.
