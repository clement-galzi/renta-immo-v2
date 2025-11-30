"""
Module de calcul du prêt immobilier.
Calcule les mensualités et le coût total d'un prêt à financement 100%.
"""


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


def calculate_loan_details(prix_achat, taux_interet, duree_pret):
    """
    Calcule tous les détails du prêt (financement à 100%).
    
    Args:
        prix_achat (float): Prix d'achat du bien (€)
        taux_interet (float): Taux d'intérêt annuel (%)
        duree_pret (int): Durée du prêt en années
        
    Returns:
        dict: Dictionnaire contenant les détails du prêt
    """
    mensualite = calculate_monthly_payment(prix_achat, taux_interet, duree_pret)
    cout_total = calculate_total_cost(mensualite, duree_pret)
    cout_credit = cout_total - prix_achat
    
    return {
        'capital_emprunte': prix_achat,
        'mensualite': mensualite,
        'cout_total': cout_total,
        'cout_credit': cout_credit,
        'nombre_mensualites': duree_pret * 12
    }
