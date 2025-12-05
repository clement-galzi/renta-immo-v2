"""
Module de calcul du prêt immobilier.
Calcule les mensualités et le coût total d'un prêt à financement 100%.
Détermine automatiquement les durées de prêt optimales pour un cashflow positif.
"""

# Taux du marché par durée de prêt
TAUX_MARCHE = {
    15: 3.4,  # Taux pour 15 ans
    20: 3.6,  # Taux pour 20 ans
}


def calculate_monthly_payment(capital, taux_annuel, duree_annees):
    """
    Calcule la mensualité d'un prêt immobilier.
    
    Formule : M = P × (r × (1 + r)^n) / ((1 + r)^n - 1)
    où :
        M = mensualité
        P = capital emprunté
        r = taux mensuel (taux annuel / 12)
        n = nombre de mois
    
    Args:
        capital (float): Montant emprunté (€)
        taux_annuel (float): Taux d'intérêt annuel (%)
        duree_annees (int): Durée du prêt en années
        
    Returns:
        float: Mensualité du prêt (€)
    """
    # Conversion du taux annuel en taux mensuel
    taux_mensuel = (taux_annuel / 100) / 12
    
    # Nombre total de mensualités
    nombre_mois = duree_annees * 12
    
    # Cas particulier : taux à 0%
    if taux_mensuel == 0:
        return capital / nombre_mois
    
    # Calcul de la mensualité
    mensualite = capital * (taux_mensuel * (1 + taux_mensuel) ** nombre_mois) / \
                 ((1 + taux_mensuel) ** nombre_mois - 1)
    
    return mensualite


def calculate_total_cost(mensualite, duree_annees):
    """
    Calcule le coût total du crédit.
    
    Args:
        mensualite (float): Mensualité du prêt (€)
        duree_annees (int): Durée du prêt en années
        
    Returns:
        float: Coût total du crédit (€)
    """
    return mensualite * duree_annees * 12


def calculate_loan_details(prix_achat, cout_renovation, taux_interet, duree_pret):
    """
    Calcule tous les détails du prêt (financement à 100% incluant rénovations).
    
    Args:
        prix_achat (float): Prix d'achat du bien (€)
        cout_renovation (float): Coût des rénovations (€)
        taux_interet (float): Taux d'intérêt annuel (%)
        duree_pret (int): Durée du prêt en années
        
    Returns:
        dict: Dictionnaire contenant les détails du prêt
    """
    capital_total = prix_achat + cout_renovation
    mensualite = calculate_monthly_payment(capital_total, taux_interet, duree_pret)
    cout_total = calculate_total_cost(mensualite, duree_pret)
    cout_credit = cout_total - capital_total
    
    return {
        'prix_achat': prix_achat,
        'cout_renovation': cout_renovation,
        'capital_emprunte': capital_total,
        'taux_interet': taux_interet,
        'duree_pret': duree_pret,
        'mensualite': mensualite,
        'cout_total': cout_total,
        'cout_credit': cout_credit,
        'nombre_mensualites': duree_pret * 12
    }


def find_minimum_rent_for_durations(prix_achat, cout_renovation, charges_mensuelles, taxe_fonciere_mensuelle):
    """
    Calcule le loyer minimum nécessaire pour être en cashflow positif
    pour chaque durée de prêt disponible (15 et 20 ans).
    
    Args:
        prix_achat (float): Prix d'achat du bien (€)
        cout_renovation (float): Coût des rénovations (€)
        charges_mensuelles (float): Total des charges mensuelles (€)
        taxe_fonciere_mensuelle (float): Taxe foncière mensuelle (€)
        
    Returns:
        dict: Dictionnaire contenant les loyers minimums pour chaque durée
    """
    capital_total = prix_achat + cout_renovation
    
    results = {
        'taux_marche': TAUX_MARCHE,
        'scenarios': {}
    }
    
    for duree in sorted(TAUX_MARCHE.keys()):
        taux = TAUX_MARCHE[duree]
        mensualite = calculate_monthly_payment(capital_total, taux, duree)
        
        # Loyer minimum = mensualité + charges + taxe foncière
        loyer_minimum_equilibre = mensualite + charges_mensuelles + taxe_fonciere_mensuelle
        
        # Loyer pour cashflow +30% : loyer - dépenses = loyer * 0.30
        # Donc : loyer * 0.70 = dépenses => loyer = dépenses / 0.70
        depenses_totales = mensualite + charges_mensuelles + taxe_fonciere_mensuelle
        loyer_minimum_plus_30 = depenses_totales / 0.70
        
        loan_details = calculate_loan_details(prix_achat, cout_renovation, taux, duree)
        
        results['scenarios'][duree] = {
            **loan_details,
            'loyer_minimum_equilibre': loyer_minimum_equilibre,
            'loyer_minimum_plus_30': loyer_minimum_plus_30,
            'charges_mensuelles': charges_mensuelles,
            'taxe_fonciere_mensuelle': taxe_fonciere_mensuelle,
            'depenses_hors_pret': charges_mensuelles + taxe_fonciere_mensuelle
        }
    
    return results
