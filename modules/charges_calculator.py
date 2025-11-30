"""
Module de calcul des charges immobilières.
Estime les charges mensuelles basées sur la surface et le prix du bien.
"""


def calculate_monthly_charges(surface, prix_achat):
    """
    Calcule les charges mensuelles estimées pour un bien immobilier.
    
    Les charges incluent :
    - Électricité parties communes : ~5€/mois pour 50m² (proportionnel)
    - Eau : ~3€/mois pour 50m² (proportionnel)
    - Ménage parties communes : ~10€/mois pour 50m² (proportionnel)
    - Provision pour travaux : 1% du prix d'achat par an
    
    Args:
        surface (float): Surface du bien en m²
        prix_achat (float): Prix d'achat du bien (€)
        
    Returns:
        dict: Dictionnaire détaillant les différentes charges
    """
    # Charges proportionnelles à la surface (base 50m²)
    ratio_surface = surface / 50
    
    electricite = 5 * ratio_surface
    eau = 3 * ratio_surface
    menage = 10 * ratio_surface
    
    # Provision pour travaux : 1% du prix par an, converti en mensuel
    travaux = (prix_achat * 0.01) / 12
    
    # Total des charges mensuelles
    total = electricite + eau + menage + travaux
    
    return {
        'electricite': electricite,
        'eau': eau,
        'menage': menage,
        'travaux': travaux,
        'total': total
    }


def get_monthly_property_tax(taxe_fonciere_annuelle):
    """
    Convertit la taxe foncière annuelle en montant mensuel.
    
    Args:
        taxe_fonciere_annuelle (float): Taxe foncière annuelle (€)
        
    Returns:
        float: Taxe foncière mensuelle (€)
    """
    return taxe_fonciere_annuelle / 12
