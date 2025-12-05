"""
Module de notification et d'affichage des résultats.
Affiche les loyers minimums nécessaires pour chaque durée de prêt.
"""


def display_market_rates(taux_marche):
    """
    Affiche les taux du marché utilisés.
    
    Args:
        taux_marche (dict): Dictionnaire des taux par durée
    """
    print("\n" + "="*60)
    print("  📊 TAUX DU MARCHÉ UTILISÉS")
    print("="*60)
    for duree, taux in sorted(taux_marche.items()):
        print(f"  • Prêt sur {duree} ans : {taux}%")
    print("="*60)


def display_charges_details(charges_details, taxe_fonciere_mensuelle):
    """
    Affiche les détails des charges.
    
    Args:
        charges_details (dict): Détails des charges calculées
        taxe_fonciere_mensuelle (float): Taxe foncière mensuelle
    """
    print("\n" + "="*60)
    print("  📊 CHARGES MENSUELLES ESTIMÉES")
    print("="*60)
    print(f"Électricité          : {charges_details['electricite']:,.2f} €")
    print(f"Eau                  : {charges_details['eau']:,.2f} €")
    print(f"Ménage               : {charges_details['menage']:,.2f} €")
    print(f"Provision travaux    : {charges_details['travaux']:,.2f} €")
    print(f"Taxe foncière        : {taxe_fonciere_mensuelle:,.2f} €")
    print("-" * 60)
    print(f"TOTAL CHARGES        : {charges_details['total'] + taxe_fonciere_mensuelle:,.2f} €")
    print("="*60)


def display_price_analysis(analysis):
    """
    Affiche l'analyse du prix par rapport au marché.
    
    Args:
        analysis (dict): Résultats de l'analyse
    """
    print("\n" + "="*60)
    print("  🏠 ANALYSE DU PRIX")
    print("="*60)
    print(f"Prix au m² du bien : {analysis['prix_m2_bien']:,.2f} €/m²")
    print(f"Prix moyen marché  : {analysis['prix_m2_marche']:,.2f} €/m²")
    
    if analysis['above_average_price']:
        print("⚠️  ATTENTION : Le bien est PLUS CHER que la moyenne du marché")
        diff = analysis['prix_m2_bien'] - analysis['prix_m2_marche']
        print(f"   Différence : +{diff:,.2f} €/m² ({(diff/analysis['prix_m2_marche']*100):.1f}%)")
    else:
        print("✅ Le bien est MOINS CHER que la moyenne du marché")
        diff = analysis['prix_m2_marche'] - analysis['prix_m2_bien']
        print(f"   Différence : -{diff:,.2f} €/m² ({(diff/analysis['prix_m2_marche']*100):.1f}%)")
    print("="*60)


def display_scenario(scenario, duree):
    """
    Affiche les détails d'un scénario de prêt avec les loyers minimums.
    
    Args:
        scenario (dict): Détails du scénario
        duree (int): Durée du prêt en années
    """
    print("\n" + "-"*60)
    print(f"  💰 PRÊT SUR {duree} ANS (Taux : {scenario['taux_interet']}%)")
    print("-"*60)
    
    print(f"\n  📋 Détails du prêt :")
    print(f"     Capital emprunté    : {scenario['capital_emprunte']:,.2f} €")
    print(f"     Mensualité          : {scenario['mensualite']:,.2f} €")
    print(f"     Coût total crédit   : {scenario['cout_credit']:,.2f} €")
    
    print(f"\n  📊 Charges mensuelles (hors prêt) : {scenario['depenses_hors_pret']:,.2f} €")
    
    print(f"\n  🎯 LOYERS MINIMUMS REQUIS :")
    print(f"     ┌─────────────────────────────────────────────────────┐")
    print(f"     │  Pour CASHFLOW = 0€      : {scenario['loyer_minimum_equilibre']:>10,.2f} €/mois  │")
    print(f"     │  Pour CASHFLOW +30%      : {scenario['loyer_minimum_plus_30']:>10,.2f} €/mois  │")
    print(f"     └─────────────────────────────────────────────────────┘")


def display_minimum_rents_analysis(rent_results, data):
    """
    Affiche l'analyse des loyers minimums pour chaque durée.
    
    Args:
        rent_results (dict): Résultats des calculs de loyers minimums
        data (dict): Données du bien
    """
    print("\n" + "="*60)
    print("  🎯 LOYERS MINIMUMS POUR RENTABILITÉ")
    print("="*60)
    
    capital_total = data['prix_achat'] + data['cout_renovation']
    print(f"\n  Capital à emprunter : {capital_total:,.2f} €")
    
    for duree in sorted(rent_results['scenarios'].keys()):
        display_scenario(rent_results['scenarios'][duree], duree)
    
    print("\n" + "="*60)
    
    # Résumé comparatif
    print("\n" + "🟢"*30)
    print("\n  📈 RÉSUMÉ COMPARATIF")
    print("-"*60)
    print(f"  {'Durée':<10} {'Loyer équilibre':<20} {'Loyer +30%':<20}")
    print("-"*60)
    
    for duree in sorted(rent_results['scenarios'].keys()):
        scenario = rent_results['scenarios'][duree]
        print(f"  {duree} ans{'':<5} {scenario['loyer_minimum_equilibre']:>10,.2f} €/mois   {scenario['loyer_minimum_plus_30']:>10,.2f} €/mois")
    
    print("-"*60)
    print("\n" + "🟢"*30 + "\n")


def display_complete_analysis(data, rent_results, charges_details, analysis):
    """
    Affiche l'analyse complète de l'investissement.
    
    Args:
        data (dict): Données du bien immobilier
        rent_results (dict): Résultats des loyers minimums
        charges_details (dict): Détails des charges
        analysis (dict): Résultats de l'analyse
    """
    display_market_rates(rent_results['taux_marche'])
    display_charges_details(charges_details, analysis['taxe_fonciere_mensuelle'])
    display_price_analysis(analysis)
    display_minimum_rents_analysis(rent_results, data)
