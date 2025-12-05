"""
Module d'analyse de rentabilité immobilière.
Analyse le prix par rapport au marché.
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


def analyze_investment(data, charges_details):
    """
    Analyse du bien immobilier (prix par rapport au marché).
    
    Args:
        data (dict): Données du bien immobilier
        charges_details (dict): Détails des charges
        
    Returns:
        dict: Résultats de l'analyse
    """
    # Vérification du prix par rapport au marché
    above_average = is_above_average_price(
        data['prix_achat'],
        data['surface'],
        data['prix_moyen_m2']
    )
    
    # Calcul de la taxe foncière mensuelle
    taxe_fonciere_mensuelle = data['taxe_fonciere_annuelle'] / 12
    
    return {
        'above_average_price': above_average,
        'prix_m2_bien': data['prix_achat'] / data['surface'],
        'prix_m2_marche': data['prix_moyen_m2'],
        'taxe_fonciere_mensuelle': taxe_fonciere_mensuelle
    }
