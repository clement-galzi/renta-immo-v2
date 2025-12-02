"""
Module de notification et d'affichage des résultats.
Affiche les résultats de l'analyse de rentabilité.
"""


def display_loan_details(loan_details):
    """
    Affiche les détails du prêt.
    
    Args:
        loan_details (dict): Détails du prêt calculés
    """
    print("\n" + "="*60)
    print("  💰 DÉTAILS DU PRÊT (Financement 100%)")
    print("="*60)
    print(f"Prix d'achat         : {loan_details['prix_achat']:,.2f} €")
    print(f"Coût rénovation      : {loan_details['cout_renovation']:,.2f} €")
    print("-" * 60)
    print(f"Capital emprunté     : {loan_details['capital_emprunte']:,.2f} €")
    print(f"Mensualité           : {loan_details['mensualite']:,.2f} €")
    print(f"Nombre de mensualités: {loan_details['nombre_mensualites']}")
    print(f"Coût total du crédit : {loan_details['cout_credit']:,.2f} €")
    print(f"Montant total payé   : {loan_details['cout_total']:,.2f} €")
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


def display_profitability_analysis(analysis):
    """
    Affiche l'analyse de rentabilité complète.
    
    Args:
        analysis (dict): Résultats de l'analyse de rentabilité
    """
    print("\n" + "="*60)
    print("  📈 ANALYSE DE RENTABILITÉ")
    print("="*60)
    
    # Comparaison au marché
    print(f"\n🏠 Prix au m² du bien : {analysis['prix_m2_bien']:,.2f} €/m²")
    print(f"📍 Prix moyen marché  : {analysis['prix_m2_marche']:,.2f} €/m²")
    
    if analysis['above_average_price']:
        print("⚠️  ATTENTION : Le bien est PLUS CHER que la moyenne du marché")
        diff = analysis['prix_m2_bien'] - analysis['prix_m2_marche']
        print(f"   Différence : +{diff:,.2f} €/m² ({(diff/analysis['prix_m2_marche']*100):.1f}%)")
    else:
        print("✅ Le bien est MOINS CHER que la moyenne du marché")
        diff = analysis['prix_m2_marche'] - analysis['prix_m2_bien']
        print(f"   Différence : -{diff:,.2f} €/m² ({(diff/analysis['prix_m2_marche']*100):.1f}%)")
    
    # Analyse de rentabilité
    print(f"\n💵 Dépenses mensuelles totales : {analysis['depenses_totales']:,.2f} €")
    print(f"💰 Cash-flow mensuel           : {analysis['cash_flow']:,.2f} €")
    print(f"📊 Taux de couverture          : {analysis['taux_couverture']:.1f}%")
    
    # Loyer minimal TOUJOURS affiché
    print("\n" + "🟢"*60)
    print(f"\n🎯 LOYER MINIMAL POUR CASHFLOW POSITIF : {analysis['loyer_minimum']:,.2f} €/mois")
    print("\n" + "🟢"*60)
    
    print("\n" + "-"*60)
    
    if analysis['auto_finance']:
        print("\n🎉 ✅ INVESTISSEMENT AUTO-FINANCÉ !")
        print(f"   Le loyer couvre toutes les dépenses avec un surplus de {analysis['cash_flow']:,.2f} €/mois")
    else:
        print("\n❌ INVESTISSEMENT NON AUTO-FINANCÉ")
        deficit = abs(analysis['cash_flow'])
        print(f"   Déficit mensuel : {deficit:,.2f} €")
        loyer_actuel = analysis['loyer_minimum'] - analysis['cash_flow']
        print(f"   Loyer actuel : {loyer_actuel:,.2f} €/mois")
        print(f"   Il manque {deficit:,.2f} €/mois pour atteindre l'équilibre")
    
    print("="*60)


def send_notification(analysis, data):
    """
    Envoie une notification si l'investissement est auto-financé.
    
    Pour cette version, affiche simplement un message console.
    Dans une version future, cela pourra envoyer un email ou une notification push.
    
    Args:
        analysis (dict): Résultats de l'analyse
        data (dict): Données du bien immobilier
    """
    if analysis['auto_finance'] and not analysis['above_average_price']:
        print("\n" + "🔔" * 30)
        print("\n🚨 ALERTE : OPPORTUNITÉ D'INVESTISSEMENT DÉTECTÉE ! 🚨\n")
        print(f"✅ Bien auto-financé avec cash-flow positif de {analysis['cash_flow']:,.2f} €/mois")
        print(f"✅ Prix inférieur à la moyenne du marché")
        print(f"\n📍 Détails du bien :")
        print(f"   - Prix : {data['prix_achat']:,.2f} €")
        print(f"   - Surface : {data['surface']:.2f} m²")
        print(f"   - Loyer : {data['loyer_mensuel']:,.2f} €/mois")
        print(f"\n💡 Cette opportunité mérite une analyse approfondie !")
        print("\n" + "🔔" * 30 + "\n")
    elif analysis['auto_finance']:
        print("\n💡 Note : Bien auto-financé mais prix au-dessus de la moyenne du marché.")
    elif not analysis['above_average_price']:
        print("\n💡 Note : Prix intéressant mais loyer insuffisant pour être auto-financé.")


def display_complete_analysis(data, loan_details, charges_details, analysis):
    """
    Affiche l'analyse complète de l'investissement.
    
    Args:
        data (dict): Données du bien immobilier
        loan_details (dict): Détails du prêt
        charges_details (dict): Détails des charges
        analysis (dict): Résultats de l'analyse
    """
    display_loan_details(loan_details)
    display_charges_details(charges_details, analysis['taxe_fonciere_mensuelle'])
    display_profitability_analysis(analysis)
    send_notification(analysis, data)
