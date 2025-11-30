"""
Module d'analyse de rentabilité immobilière.
Détermine si un investissement est rentable et auto-financé.
"""


def is_above_average_price(prix_achat, surface, prix_moyen_m2):
    """
    Vérifie si le prix d'achat est supérieur au prix moyen du marché.
    
    Args:
        prix_achat (float): Prix d'achat du bien (€)
        surface (float): Surface du bien (m²)
        prix_moyen_m2 (float): Prix moyen au m² du marché (€/m²)
        
    Returns:
        bool: True si le bien est plus cher que la moyenne
    """
    prix_m2_bien = prix_achat / surface
    return prix_m2_bien > prix_moyen_m2


def calculate_profitability(loyer_mensuel, mensualite_pret, charges_mensuelles, taxe_fonciere_mensuelle):
    """
    Calcule la rentabilité de l'investissement.
    
    Args:
        loyer_mensuel (float): Loyer mensuel (€)
        mensualite_pret (float): Mensualité du prêt (€)
        charges_mensuelles (float): Total des charges mensuelles (€)
        taxe_fonciere_mensuelle (float): Taxe foncière mensuelle (€)
        
    Returns:
        dict: Dictionnaire contenant les indicateurs de rentabilité
    """
    # Dépenses mensuelles totales
    depenses_totales = mensualite_pret + charges_mensuelles + taxe_fonciere_mensuelle
    
    # Cash-flow mensuel (positif = rentable)
    cash_flow = loyer_mensuel - depenses_totales
    
    # L'investissement est auto-financé si le cash-flow est positif ou nul
    auto_finance = cash_flow >= 0
    
    # Calcul du loyer minimum pour être auto-financé
    loyer_minimum = depenses_totales
    
    # Taux de couverture (loyer / dépenses)
    taux_couverture = (loyer_mensuel / depenses_totales * 100) if depenses_totales > 0 else 0
    
    return {
        'depenses_totales': depenses_totales,
        'cash_flow': cash_flow,
        'auto_finance': auto_finance,
        'loyer_minimum': loyer_minimum,
        'taux_couverture': taux_couverture
    }


def analyze_investment(data, loan_details, charges_details):
    """
    Analyse complète de l'investissement immobilier.
    
    Args:
        data (dict): Données du bien immobilier
        loan_details (dict): Détails du prêt
        charges_details (dict): Détails des charges
        
    Returns:
        dict: Résultats complets de l'analyse
    """
    # Vérification du prix par rapport au marché
    above_average = is_above_average_price(
        data['prix_achat'],
        data['surface'],
        data['prix_moyen_m2']
    )
    
    # Calcul de la taxe foncière mensuelle
    taxe_fonciere_mensuelle = data['taxe_fonciere_annuelle'] / 12
    
    # Analyse de rentabilité
    profitability = calculate_profitability(
        data['loyer_mensuel'],
        loan_details['mensualite'],
        charges_details['total'],
        taxe_fonciere_mensuelle
    )
    
    return {
        'above_average_price': above_average,
        'prix_m2_bien': data['prix_achat'] / data['surface'],
        'prix_m2_marche': data['prix_moyen_m2'],
        'taxe_fonciere_mensuelle': taxe_fonciere_mensuelle,
        **profitability
    }
